# Speko -- VC Investment Memo

**Company:** Speko
**Batch:** YC S26
**Location:** San Francisco, CA
**Team Size:** 4
**Website:** https://speko.ai
**Founders:** Beknazar Abdikamalov (ex-CTO/Co-founder Hupo, ex-Amazon)
**YC Partner:** Tyler Bosmeny
**Status:** Active

---

## 1. Industry Reality and Underlying Pain

Voice AI agents -- phone bots, conversational assistants, interactive voice response systems -- are becoming a primary customer interface across industries from healthcare to financial services to e-commerce. The market for voice AI infrastructure is expanding rapidly, driven by the improving quality of speech-to-text (STT), large language models (LLM), and text-to-speech (TTS) components. However, the builder experience is fragmented in a structurally problematic way.

There are 50+ providers and 150+ models across the voice AI stack. Each provider has different strengths by language: a model that achieves best-in-class word error rate on English may perform poorly on Hindi, Norwegian, or Tamil. A TTS model that sounds natural in Spanish may produce robotic output in Telugu. Latency profiles vary by provider, by geography, by time of day. Pricing differs significantly across providers at scale. And every voice application has idiosyncratic requirements -- some optimize for lowest latency, others for highest quality, others for cost efficiency per minute.

The consequence is that building a production-grade multilingual voice agent requires continuous benchmarking, A/B testing, provider relationship management, and manual routing logic that consumes significant engineering time. A team that wants to serve customers in eight languages with best-available quality at each language has to maintain integrations with potentially a dozen different STT providers, multiple LLM backends, and several TTS systems -- and re-evaluate those choices every few months as the model landscape shifts.

## 2. Why This Problem Deserves a Company Now

Two forces make this problem urgent now rather than in two years. First, the voice AI model landscape is actively in its fastest period of change. Models release monthly; performance rankings shift; new providers enter. The operational burden of staying current is growing faster than any individual team can manage. Second, voice AI agents are moving from experimental to production-critical: companies are deploying phone agents that handle tens of thousands of calls per month. A 2% word error rate improvement or a 50ms latency reduction has measurable impact on task completion rates and customer satisfaction.

OpenRouter demonstrated that a model routing and aggregation layer for text LLMs could become a significant business -- Speko is applying this insight explicitly to the voice stack (their tagline is literally OpenRouter for Voice). Speko's equivalent insight is that voice is harder to aggregate because routing must happen at the language level, the modality level (STT vs. LLM vs. TTS), and the session level simultaneously.

The company's decision to measure and publish benchmarks (word error rate by language, latency percentiles, Arena Elo for TTS quality) is both a product feature and a content marketing strategy that creates ongoing credibility.

## 3. What Customers Did Before

Teams building voice agents faced three inadequate approaches:

- Single-provider commitment: Pick one STT provider (Deepgram, AssemblyAI, OpenAI Whisper) and use it for all languages. Simple operationally but suboptimal quality for non-primary languages, and creates hard dependency risk.
- Manual multi-provider routing: Build and maintain custom integration code for each provider, write routing logic based on language detection, and manually benchmark providers on an irregular cadence. Engineering-intensive and operationally fragile.
- Voice agent platform lock-in: Use a full-stack voice platform (VAPI, Bland, Retell) that makes infrastructure decisions on the builder's behalf. Simpler to start but opaque about underlying model selection, limited control over cost/quality trade-offs.

None of these options provides what Speko offers: a unified API that benchmarks models by language, routes dynamically, and gives builders full control over the cost/quality/latency trade-off -- without requiring them to maintain the benchmarking infrastructure themselves.

## 4. Product Mechanics

Speko is a unified API and routing layer across the voice AI stack -- STT, LLM, and TTS -- that routes to the best model for a given session based on language, optimization objective, and provider availability.

Key mechanics:
- Single API key: One integration replaces separate accounts and API integrations with 50+ providers.
- 150+ models across STT, LLM, TTS: Aggregated model catalog spanning Deepgram, AssemblyAI, Anthropic, OpenAI, and dozens of other providers.
- Language-level routing: Speko measures model performance language by language (English, Arabic, French, German, Hindi, Norwegian, Spanish, Tamil, Telugu, and more) and routes sessions to the best-performing model for that language.
- Optimization modes: Builders select their priority -- Latency, Balanced, Quality, or Cost -- and the router weights accordingly.
- Pre-session routing: The routing decision is made when the session opens, not during the stream. Authentication runs once at socket upgrade; upstream HTTP connections come from pre-warmed pools. This design eliminates latency overhead from the routing layer itself.
- Benchmarks published openly: Speko publishes benchmarks at benchmarks.speko.ai -- word error rate on FLEURS, latency percentiles, LLM Arena Elo from human A/B votes on phone-agent lines, TTS time-to-first-token.
- Agents Platform: Users can describe a voice agent in plain English, assign a voice, get a phone number, and receive transcripts.

## 5. Key Wedge and Differentiation

Speko's primary wedge is measured, language-specific routing for the full voice stack. The insight that distinguishes Speko from generic API aggregators is that voice model quality is not universal -- it varies dramatically by language, accent, and acoustic condition.

Key advantages:
- Benchmark data as moat: The benchmarking infrastructure (word error rate by language, latency by geography, human Elo ratings) is expensive to build and maintain. It becomes more valuable over time as the dataset grows and as Speko adds languages and models.
- Routing neutrality: Unlike voice agent platforms that have incentives to favor certain providers, Speko's value proposition is provider-agnostic optimization.
- Pre-session routing design: The architectural decision to route before the stream, not during it, means Speko adds no latency overhead to live sessions.
- Transparency: Published benchmarks create a community of validation -- researchers, developers, and competitors can verify claims, building trust in ways that opaque routing systems cannot.

The OpenRouter comparison is apt but the voice problem is harder, which is both a moat and a risk. Voice routing requires coordinating three separate model types (STT, LLM, TTS) in a real-time streaming context with strict latency budgets.

## 6. Customer Profile

Primary buyers:
- Voice agent developers and startups: Teams building phone agents, conversational AI systems, and voice-enabled applications who need to support multiple languages and want best-available performance without maintaining their own benchmarking infrastructure.
- Companies with multilingual voice requirements: Businesses serving customers across multiple linguistic regions (e.g., a fintech operating in the US, Brazil, Germany, and India) where a single STT provider produces unacceptable quality in some markets.
- Voice AI platform builders: Companies building higher-level voice agent products who want to source the best-possible underlying models without managing provider relationships directly.

Secondary buyers:
- Enterprise contact centers migrating from legacy IVR to AI voice agents, where quality and language coverage are critical requirements.
- Research organizations and AI labs benchmarking voice model performance who value the published benchmarking framework.

## 7. Business Model and Pricing

Speko's model is usage-based pricing on API calls -- a margin on top of underlying provider costs, with potential volume discounts at scale. This is the standard aggregation layer business model.

The revenue structure:
- Pass-through with margin: Speko pays provider costs and charges developers a markup that reflects the value of the routing intelligence, unified billing, and reliability layer.
- Potential flat subscription tier: A monthly platform fee for access to the routing infrastructure, benchmarks, and support.
- Enterprise contracts: Custom pricing for large contact center deployments with SLA guarantees and dedicated support.

The key unit economics question is margin sustainability as providers commoditize and as large customers negotiate direct provider relationships. However, the routing intelligence, benchmarking data, and reduced engineering overhead represent genuine value justifying a premium over direct provider access.

## 8. Competitive Landscape

- OpenRouter: The text LLM aggregator that Speko explicitly benchmarks against as an analogy. OpenRouter is not a competitor -- it does not do voice. It is the aspirational business model.
- VAPI / Bland / Retell AI / Hamming: Full-stack voice agent platforms that include infrastructure decisions for the builder. Competitors for the quick-ship use case; Speko is better positioned for teams that want model control and multilingual optimization.
- Deepgram / AssemblyAI / Whisper (direct): Individual STT providers. Developers who pick one and stay with it are the baseline Speko must displace.
- PlayHT / ElevenLabs / Cartesia (direct): Individual TTS providers -- similar dynamic to STT.
- Portkey / LiteLLM: LLM routing and gateway tools that include some voice capabilities; less focused on the full STT-LLM-TTS pipeline and language-specific routing.
- LiveKit: Real-time communication infrastructure used by many voice agent builders; orthogonal to Speko (Speko routes models; LiveKit routes audio streams).

The most significant competitive risk is that major voice providers build native aggregation and routing features, reducing switching cost from single-provider to multi-provider.

## 9. Expansion Path

1. Language coverage expansion: Each additional language measured and covered in the routing system expands the addressable market. Languages where model quality varies most dramatically across providers are the highest-value additions.
2. Model type expansion: Adding specialized models -- emotion detection, speaker diarization, noise cancellation, voice activity detection -- to the routing layer makes Speko a more complete infrastructure choice.
3. Observability and analytics: As Speko sits in the session path for production voice workloads, conversation analytics, quality monitoring dashboards, and anomaly detection are natural adjacent products.
4. Enterprise contact center: Large-scale deployments in regulated industries (financial services, healthcare) require compliance controls, data residency, dedicated infrastructure, and SLAs.
5. Voice AI benchmark authority: The published benchmarking framework could become the industry-standard reference -- the equivalent of MLPerf for voice.
6. Geographic infrastructure expansion: Adding PoPs in EU, APAC, and LATAM reduces latency for non-US voice workloads and opens enterprise markets with data residency requirements.

## 10. What Is Missing from Public Data

- Revenue and API call volume -- too early-stage for disclosed metrics; understanding growth trajectory is critical.
- Provider commercial arrangements -- whether Speko has negotiated volume pricing with underlying providers affects margin sustainability.
- Benchmark methodology independence -- who validates the published benchmarks, and whether they are independently audited or self-reported.
- Routing accuracy -- how often the recommended route is actually optimal for a given customer's specific voice workload vs. published benchmark conditions.
- Session failure and fallback handling -- how Speko handles provider outages during live voice sessions, and what reliability guarantees exist.
- Team composition beyond founder -- only one founder is listed publicly; technical depth of the remaining 3 team members is unclear.
- Customer case studies -- no public reference customers or deployment examples visible.

## 11. Founder Interview Questions

1. How many production voice sessions are routing through Speko per month today, and what is the month-over-month growth rate?
2. Your benchmarks are published at benchmarks.speko.ai -- how often are they refreshed, and how do you handle the situation where a model provider updates their model mid-benchmark cycle?
3. OpenRouter has become a significant business in text LLM routing. Where do you think the equilibrium margin for voice routing settles, and what prevents a large provider from commoditizing the aggregation layer?
4. Your routing decision is made at session open -- how do you handle language misidentification at the start of a call (e.g., a user expected to speak English who opens in Spanish), and does the router ever reassign mid-session?
5. VAPI, Bland, and Retell offer full-stack voice platforms that make model decisions for the developer. What is your pitch to a developer evaluating Speko vs. one of those platforms -- when should they choose you?
6. Beknazar, you co-founded Hupo with backing from DST Global and Meta. What did you learn from that experience about enterprise sales and B2B go-to-market that you are applying differently at Speko?
7. What are the two or three language/model combinations where Speko routing delivers the most dramatic quality improvement over a single-provider approach, and do you have customer data to quantify that improvement?
8. As voice AI providers consolidate and larger players (OpenAI, Google, Amazon) expand their voice capabilities, how does Speko's routing value proposition hold up if the model landscape contracts from 150 models to 20 dominant ones?
9. You support 46 of 50 routable models today -- what are the 4 that are not yet routable, and what technical or commercial challenges are blocking them?
10. What does your ideal enterprise customer look like, and have you run any pilots at that scale -- 10,000+ calls per month -- where you can point to measurable outcome improvements from routing?
