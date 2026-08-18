# Roark -- Investment Memo

**Batch:** W25 | **Stage:** Early | **Location:** San Francisco (remote: London, Malta)
**Tagline:** Test, monitor, and improve your voice agents
**Website:** https://roark.ai

---

## 1. Industry Reality and Underlying Pain

Voice AI has crossed from novelty to infrastructure. Enterprises in healthcare, financial services, insurance, and customer support are deploying autonomous voice agents at scale -- agents that dial outbound, handle inbound support, collect payments, book appointments, and execute regulated workflows. The market is not hypothetical; it is compounding fast, carried by platforms like Vapi, Retell, LiveKit, and Pipecat that have abstracted away telephony plumbing and made it dramatically easier to stand up a calling agent.

The problem that has not been solved is the quality layer underneath. A software deployment fails deterministically -- the test suite catches it or the error log does. A voice agent fails probabilistically, contextually, and often silently. The mispronounced drug name, the dead air after a database lookup, the agent paying out a refund before verifying identity -- none of these appear in a log file. They appear when a customer complains, a compliance audit surfaces, or the SLA degrades and no one can explain why. Teams building voice AI in 2025 are flying instruments-only in thick fog: they know their agents sometimes fail, they do not know when, at what rate, in which accent, or under what volume.

The deeper pain is that even diligent teams using transcript review and LLM-graded evaluations are measuring a shadow of the problem. A transcript tells you what the agent said; it does not tell you how it sounded. Mispronunciation, emotional flatness, barge-in mishandling, and pace failures all live in the audio signal, not the text. This is not a gap that better prompting closes.

---

## 2. Why This Problem Deserves a Company Now

Three forces converged in 2024-2025 to make this a right-now opportunity.

**Volume threshold crossed.** Voice AI was a research curiosity; it is now handling tens of millions of production calls per month across companies that have real SLAs and real regulators. When call volume is five thousand a month, a founder can manually review failures. At ten million minutes processed, manual review is structurally impossible -- you need a measurement system.

**Regulated verticals adopting fast.** Healthcare, finance, and insurance are deploying voice AI because the labor arbitrage is too large to ignore. These verticals cannot tolerate silent failure modes -- a HIPAA violation surfaced by a voice agent is an existential event. This is exactly the moment when a compliance-first observability layer becomes a procurement requirement, not a nice-to-have.

**Voice AI platforms matured without QA.** Vapi, Retell, and peers created an ecosystem of voice AI builders who are not telephony engineers -- they are software developers moving fast. Fast-moving developers shipping production voice AI without purpose-built testing tooling is the same pattern that created the entire software testing industry. Roark is positioned as the Datadog or PagerDuty for conversational audio.

Roark's own traction number is the clearest signal: 10 million minutes of calls processed in the first six months. For a three-person team, that is a meaningful data volume signal, not a vanity metric.

---

## 3. What Customers Did Before

Before Roark, the default toolkit was improvised:

- **LLM-graded transcript review.** Teams piped call transcripts to GPT-4 and asked it to score for resolution, empathy, and policy compliance. This approach misses everything that lives in audio: pronunciation, pace, dead air, and emotional register.
- **Manual spot-checking.** QA engineers listened to a sample of calls each week. Non-scalable past a few thousand calls per month and statistically insufficient for catching tail failures.
- **Custom internal eval harnesses.** Larger teams built proprietary simulation frameworks -- expensive to build, expensive to maintain, and almost universally abandoned once the team's priorities shifted.
- **Logging platform instrumentation.** Teams sent call metadata to Datadog or Splunk, but these tools are agnostic to conversational semantics -- they can tell you a call lasted four minutes, not that the agent violated disclosure policy on minute two.
- **Nothing.** The most common answer: ship and wait for complaints.

---

## 4. Product Mechanics

Roark operates as a three-module platform that forms a closed loop:

**Simulation and Pre-Launch Testing.** Before an agent ships, Roark runs it against a library of configurable synthetic callers -- the angry customer, the rambler, the interrupter, the non-native English speaker. These are audio-level profiles with accent characteristics, speech timing patterns, and behavioral scripts. The simulation layer supports adversarial red-teaming (prompt injection, jailbreaks, social engineering), 45 languages and native dialects, peak-volume load testing with hundreds of concurrent callers, always-on health checks, and regression suites that diff against a green baseline. The simulation integrates into CI/CD -- every prompt commit triggers the test suite before it merges.

**Post-Call Analysis.** Every production call is scored as it lands across 64+ metrics organized into four clusters: audio-native (pronunciation, accent clarity, emotion, vocal stress, pace, interruptions), conversational (resolution, empathy, task success, hallucination, repetition, tone), compliance (disclosures, PII exposure, identity check, script adherence), and performance (time-to-first-word, turn latency, ASR word error rate, barge-in handling). The critical differentiator is that Roark does not run an LLM over the transcript -- it runs purpose-built audio models on the call recording itself. Issues are auto-filed, clustered with lookalikes across calls, and tracked through resolution. Alerts fire to Slack or webhooks when any metric crosses a threshold. OTEL-compatible traces break each turn into ASR, LLM, TTS, and network spans, enabling per-component latency attribution.

**Self-Improvement Loop.** When post-call analysis identifies a recurrent failure, Roark converts it into a simulation scenario, runs candidate fixes (prompt edits, model swaps, TTS phoneme hints, tool additions) against that scenario, ranks them by simulated win rate, and presents the winning candidate as an explicit reviewable change -- a prompt diff lined up against the failing version. The human reviews and applies; Roark then monitors post-deploy call quality to confirm the metric moved on live traffic. This loop -- catch, reproduce, draft fix, verify -- is the product's north star and the moat that deepens with every customer.

---

## 5. Key Wedge and Differentiation

**Audio-native models are the core technical moat.** Every competitor in the conversational AI quality space -- Langfuse, LangSmith, Arize, and most internal tools -- grades transcripts with a general-purpose LLM. Roark has built purpose-built audio models that measure the actual signal the caller experienced. This is a different dataset, a different modeling problem, and a different infrastructure investment. It is meaningfully harder to replicate than an LLM-over-text eval layer.

**The closed loop creates compounding defensibility.** Simulation without monitoring is guesswork; monitoring without simulation gives you diagnoses without cures. Roark connects both into a workflow where every production failure automatically seeds the next simulation scenario. Each customer who ships through the loop generates proprietary failure-and-fix pairs that make the platform smarter -- a flywheel competitors entering with a point solution cannot spin from day one.

**SOC 2 Type II and HIPAA BAA from day one.** For teams shipping voice AI in healthcare and financial services, compliance is a hard gate. Roark has cleared it pre-revenue at scale, which compresses enterprise sales cycles significantly. Most YC-stage competitors have not done this work.

**Ecosystem neutrality.** Roark integrates with Vapi, Retell, LiveKit, Pipecat, and any WebSocket-based platform. It is not an opinionated platform play -- it is an observability layer that serves the whole ecosystem. This is a significant distribution advantage in a market where no single voice AI platform has won.

---

## 6. Customer Profile

**Primary buyer:** Engineering teams at companies that have already shipped a production voice AI agent and are beginning to feel the operational weight of managing it at scale. The champion is the founding engineer or voice AI lead who is spending too much time manually reviewing calls or triaging complaints they cannot explain.

**Secondary buyer:** Head of AI or CTO at a company entering a regulated vertical -- healthcare scheduling, insurance claims, financial services -- where a voice AI failure is not just a bad review but a compliance event.

**Industries with highest fit:** Healthcare (appointment scheduling, medication adherence, patient intake), financial services (collections, advisory, compliance-heavy workflows), insurance (claims, policy explanation, first notice of loss), and high-volume customer support operations.

**Company size:** Startups and growth-stage companies with dedicated voice AI engineering capacity, plus enterprise teams inside large organizations deploying voice AI as a product line. The Fortune 500 logos in imagery (AT&T, Aircall, Podium) suggest the enterprise motion is real.

---

## 7. Business Model and Pricing

Roark's public-facing entry point is usage-based: start free with USD 50 in credit, no card required. This is a deliberate bottom-up PLG wedge into developer teams -- get the first scored call in under a minute, demonstrate immediate value, then expand to paid tiers as volume and team size grow.

The underlying pricing logic is almost certainly per-minute-processed or per-call-analyzed, consistent with the observability and monitoring category. Simulation testing is likely a separate pricing dimension -- either per simulated call or as a platform tier.

Enterprise pricing would layer in: volume discounts on call analysis, dedicated simulation environments, SSO/SAML, RBAC, custom data retention, and SLA support. The compliance posture (SOC 2 Type II, HIPAA BAA, ISO 27001 in progress) is the unlock for enterprise ACVs in the USD 50K-500K range.

---

## 8. Competitive Landscape

**General observability platforms (Datadog, New Relic, Honeycomb):** Excellent for infrastructure metrics, completely blind to conversational semantics and audio quality. Not a substitute.

**LLM observability platforms (Langfuse, LangSmith, Arize Phoenix):** Good for tracing LLM calls and token-level evals on text. None have purpose-built audio models or voice-specific simulation. Transcript-over-LLM eval is their ceiling; Roark's floor is higher.

**Voice AI platform-native analytics (Vapi, Retell dashboards):** Platforms offer basic analytics (call duration, latency, completion rate) but have no incentive to build deep quality evaluation -- their job is to run the infrastructure, not to critique it. Teams running multi-platform stacks need platform-agnostic monitoring.

**Internal QA tools:** Large enterprises sometimes build bespoke eval harnesses. These are expensive to build and maintain, almost never generalized, and lack the simulation and audio-model layers Roark provides.

**Potential entrants:** The voice AI platforms themselves could vertically integrate QA tooling. However, Roark's audio-native models and compliance posture would take years to replicate, and platform-level monitoring has historically been commoditized by independent observability vendors.

---

## 9. Expansion Path

**Near-term:** Expand language and accent coverage (currently 45 languages, growing), deepen industry-specific metric libraries (healthcare compliance metrics, financial disclosure scripts), and release native integrations for more platforms.

**Medium-term:** The self-improvement loop is currently human-gated -- Roark drafts the fix, the engineer applies it. The next step is agentic application: Roark proposes, the engineer approves, the deploy happens automatically. This moves Roark from observability tool to autonomous AI agent manager -- a much larger and stickier product category.

**Long-term:** Data network effects. Roark will accumulate the world's largest labeled dataset of voice AI failures: what broke, in what context, what fix worked. This dataset is proprietary, non-replicable by any competitor without comparable customer density, and potentially valuable as a fine-tuning corpus for the next generation of voice AI foundation models.

**Adjacent expansion:** Chat-based agent monitoring is already listed as a capability. This extends Roark's TAM from voice-only to the full conversational AI stack.

---

## 10. What Is Missing from Public Data

- **Revenue and paying customer count.** The 10M-minute figure is compelling but it is unclear how much is paid vs. free-tier exploration. Understanding conversion rate from free to paid is critical.
- **Gross margin.** Purpose-built audio model inference is computationally expensive. If Roark is running real-time audio analysis on 10M minutes of calls, compute costs matter significantly to unit economics.
- **Audio model provenance.** Are the audio-native models proprietary, fine-tuned from open-source (Whisper, wav2vec), or licensed from third parties? The depth of the moat depends on the answer.
- **Customer concentration and churn.** A few large customers can produce 10M minutes. If the metric reflects one or two anchor accounts, the business is fragile.
- **Retention and expansion metrics.** NRR is the key signal for an infrastructure play like this.
- **Go-to-market motion.** The PLG entry point is clear; whether Roark has a working enterprise sales motion is not visible from public data.

---

## 11. Founder Interview Questions

1. The 10 million minutes figure is striking for a three-person W25 team -- walk me through how those minutes break down between free-tier exploration and paying customers, and what the conversion rate looks like.

2. Your core technical claim is audio-native evaluation models rather than LLM-over-transcript. Can you describe the technical architecture of those models -- are they proprietary trained models, fine-tuned open-source, or third-party -- and what it would take for a well-funded competitor to replicate them in 12 months?

3. The self-improvement loop is the most differentiated and most ambitious part of the product. How many customers are actively running the full loop versus just using post-call analysis alone, and what does friction in the loop look like for early adopters?

4. Voice AI platforms like Vapi and Retell could theoretically build quality monitoring natively. How do you think about the risk of your primary distribution partners becoming your primary competitors?

5. You serve healthcare, finance, and insurance -- all highly regulated. Walk me through a recent enterprise procurement process: who was the economic buyer, what was the sales cycle, and what was the decisive evaluation criterion?

6. Compute is expensive when you are running audio models on every production call at scale. What does your gross margin look like on a per-minute basis at current volume, and what does the unit economics model look like at 10x current scale?

7. The CI integration for simulation testing implies developers are embedding Roark into their deployment pipelines -- a significantly stickier integration than a SaaS dashboard. How many customers have done this, and what does the integration typically look like?

8. Your founding story is built on scars from regulated-industry voice AI deployment. How does that inform your product roadmap prioritization -- where are you investing the next six months of engineering bandwidth?

9. The data network effect thesis is compelling: you accumulate proprietary failure-and-fix pairs that competitors cannot replicate. Have you thought about what happens if a large voice AI platform or an AI lab building foundation models for voice wants to acquire that dataset?

10. With a team of three, you are managing monitoring infrastructure for millions of production calls. What is the organizational constraint that worries you most as you scale: compute cost, sales capacity, model quality, or something else entirely?
