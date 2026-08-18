# Investment Memo: Liva AI

**Batch:** S25 | **Stage:** Pre-seed / Early | **Team:** 4 | **Location:** San Francisco, CA
**Category:** AI Data Infrastructure -- Speech and Multimodal Training Data

---

## 1. Industry Reality and Underlying Pain

The speech AI industry is experiencing a structural data crisis. Frontier voice models -- powering conversational agents, voice assistants, and real-time speech interfaces -- are trained predominantly on internet-scraped audio: podcasts, YouTube transcripts, audiobooks. This corpus is abundant but systematically biased. It over-represents studio-quality recordings, broadcast English, and scripted speech. It under-represents the conversational registers, emotional textures, natural pausing, cross-talk, and dialectal variation that define how humans actually speak to each other.

The result is a measurable quality gap. Current speech models respond fluently but unnaturally -- they cannot interrupt gracefully, fail to adapt pacing and tone to context, miss pragmatic signals like hesitation and repair, and collapse in noise or accent conditions that real users present. Model labs building voice products (OpenAI Voice, ElevenLabs, Hume AI, Google conversational agents) know this gap exists but lack a systematic supply of targeted training examples to close it. Data labeling generalists (Scale AI, Appen, Surge HQ) can collect audio but cannot design the linguistically sophisticated collection protocols that speech post-training demands.

The underlying pain is a mismatch between what is tractable to collect at scale and what speech models actually need to improve on the dimensions users care about: naturalness, turn-taking timing, emotional responsiveness, and adaptability to speaking style.

---

## 2. Why This Problem Deserves a Company Now

Three forces converge in 2025 to make this the right moment:

**Voice AI is entering the product layer.** Voice mode is live in ChatGPT, Gemini, and Claude. Companies building on these models are discovering that the residual uncanniness -- stiff prosody, robotic pacing, missed cues -- is the primary friction point preventing mainstream adoption of voice interfaces. The demand for naturalness improvements is no longer academic; it has clear product value.

**Post-training as a discipline is maturing.** The field now distinguishes pre-training (web-scale data) from post-training (targeted, curated data). RLHF, DPO, and synthetic preference data have demonstrated that small, high-quality targeted datasets can dramatically shift model behavior on specific dimensions. Speech post-training -- applying the same paradigm to conversational quality -- is a logical next step and requires real human conversational data that cannot be synthesized.

**The evaluation gap creates an entry point.** Nobody has built rigorous methods to measure conversational naturalness, turn-taking quality, or emotional appropriateness in speech models. Liva occupies both sides: data collection and conversational evaluation. This is the same combined data-plus-evaluation wedge that Scale AI used to establish moats in vision and text.

---

## 3. What Customers Did Before

Model labs and enterprise voice AI teams without Liva faced three inadequate paths:

- **DIY collection:** Hiring contractors through Mechanical Turk or Prolific to record audio to internal specs. This required significant internal tooling, protocol design expertise, quality assurance infrastructure, and time. Most labs lacked dedicated teams for this work.
- **Generalist data labeling vendors:** Scale AI, Appen, and Surge could organize large workforces but provided commodity collection -- little expertise in designing linguistically meaningful collection protocols for conversational speech, post-training annotation, or evaluation frameworks.
- **Synthetic data:** TTS-generated or LLM-scripted conversations provided volume but no ground truth naturalness. Models trained on synthetic speech exhibit artifacts that hurt rather than help naturalness scores.

None of these paths solved for the specific need: expert-designed, targeted collection of real human conversational data with the annotation layers needed for speech post-training.

---

## 4. Product Mechanics

Liva AI operates as a research and data services company with three interlinked offerings:

**Speech Post-Training Data:** Liva designs and executes targeted data collection programs for model labs. Unlike generic audio collection, Liva protocols specify the conversational scenarios, speaker demographics, emotional registers, and interaction conditions (interruption scenarios, emotionally loaded exchanges, noisy environments) most likely to improve model behavior on specific failure modes.

**Conversational Evaluation:** Liva develops measurement frameworks for dimensions that lack standard benchmarks -- naturalness, turn-taking timing, emotional appropriateness, interruption handling. These evaluations go beyond automated metrics to include structured human judgment protocols. This is the harder and more defensible capability: evaluation methodology is less commodity than data collection.

**Human Data Catalog:** Liva appears to maintain a catalog of existing datasets as well as the ability to design custom collection programs. The catalog creates recurring value from prior collection investments; the custom capability generates project revenue.

The founder background -- building a patient audio data collection study at MIT at 18, IEEE-published research on audio AI -- suggests the collection protocol design competency is founder-driven and genuinely differentiated from generalist vendors.

---

## 5. Key Wedge and Differentiation

Liva's wedge is domain expertise in conversational speech data design, not scale. This is meaningfully different from the commodity data labeling market.

Specific differentiation factors:

- **Protocol design over workforce management.** The value Liva delivers is knowing which conversational scenarios, speaker conditions, and annotation schemas will actually move model quality. This is closer to a research consultancy than a staffing agency.
- **Evaluation as a companion product.** By building conversational evaluation alongside data collection, Liva can provide a feedback loop that justifies ongoing data investment: measure the gap, close it, measure again. This is the same moat that drove Scale AI's early defensibility.
- **Founder credibility with labs.** Ashley Mo's published research on audio AI and demonstrated ability to execute targeted collection programs provides credibility with technical buyers at model labs in a way that a generalist vendor cannot replicate quickly.

The risk is that this expertise advantage is narrow and potentially replicable by well-resourced labs building internal teams. The thesis requires that demand for externally sourced speech data grows faster than labs willingness to build internal capability.

---

## 6. Customer Profile

**Primary buyer:** AI model labs building voice or conversational AI products. Near-term targets likely include ElevenLabs, Hume AI, Inflection AI, Sesame, and the voice teams within larger labs (OpenAI, Google DeepMind, Anthropic). These buyers have clear budgets for data acquisition and evaluation, understand the ROI of targeted training data, and are constrained by the same internet-data quality ceiling.

**Secondary buyer:** Enterprise teams building custom voice applications on top of foundation models who need evaluation benchmarks and fine-tuning data specific to their use case -- for example, a healthcare company deploying a voice intake agent that needs to handle distressed or elderly speech.

**Buyer characteristics:** Technical buyers (ML researchers, post-training leads) who can evaluate quality of collection protocols; annual or project-based procurement cycles; high willingness to pay for demonstrably impactful data.

---

## 7. Business Model and Pricing

Based on public information, Liva operates on a project-based services model for custom data collection programs and potentially a catalog/licensing model for existing datasets. This is consistent with the early-stage data labeling and AI data industry norm.

Key dynamics:
- Project revenue is likely $50K to $500K per engagement depending on collection volume and annotation complexity. Premium pricing is justified by protocol design expertise vs. commodity per-hour or per-unit pricing from generalist vendors.
- Catalog licensing provides recurring revenue from assets built once, though dataset depreciation as models improve is a risk.
- The post-training and evaluation services line (ongoing measurement) is the highest-value potential offering if Liva can productize it.

The business model challenge at this stage is that project-based revenue is lumpy and does not compound easily. The path to durable margins requires either scaling the workforce efficiently or moving toward a platform/catalog model where collection cost is amortized.

---

## 8. Competitive Landscape

**Generalist data labeling:** Scale AI, Appen, Surge HQ, Labelbox. These players have workforce and tooling scale but limited speech domain expertise. They are customers default option but not their ideal option for specialized speech post-training work.

**Synthetic data companies:** Companies offering TTS-generated training data (Respeecher, various generative audio startups). These are complementary for some use cases but cannot replace real conversational data for naturalness post-training.

**Internal data teams at labs:** The most significant competitive threat. As voice AI becomes strategic, labs invest in proprietary data collection infrastructure. Liva's value proposition depends on remaining competitive on quality and turnaround speed versus internal builds.

**Adjacent audio data companies:** Mozilla Common Voice (open source, limited conversational quality), niche academic data providers. These are partial substitutes for catalog purchases but not for targeted custom collection.

The market is not yet crowded at the speech post-training data niche specifically, which represents Liva's window.

---

## 9. Expansion Path

**Near term:** Establish two or three anchor relationships with model labs for post-training data programs. Use these to validate collection protocols and pricing. Build out evaluation methodology as a separable offering.

**Medium term:** Expand into adjacent modalities -- video and audio (multimodal training data), specifically for models learning to interpret facial expressions, lip movements, and gesture-speech synchrony. The company name and product positioning suggest this is already part of the product vision.

**Longer term:** Platform play where Liva becomes the standard infrastructure for speech and multimodal model evaluation -- analogous to what Hugging Face benchmarks or HELM became for text models. This requires winning on evaluation methodology, not just data collection.

A potential enterprise expansion path is selling evaluation-as-a-service to companies deploying voice AI in regulated industries (healthcare, financial services) where measurement of naturalness and error rates carries compliance value.

---

## 10. What Is Missing from Public Data

- **Revenue or customer traction.** No disclosed customers, revenue figures, or data volume. It is unclear whether Liva has closed initial paid engagements with model labs or is still in the pre-revenue prototype phase.
- **Team composition beyond founders.** With 4 people, Liva's workforce capacity for data collection is very limited. The degree to which data collection is outsourced versus directly managed is not public.
- **Specific collection methodology.** The protocols Liva uses to design collection scenarios are the core IP, and these are not disclosed.
- **Pricing and deal terms.** No public pricing signals beyond the general project-based model inferred from the industry.
- **Competitive differentiation evidence.** No published comparison of Liva-collected data against alternatives in terms of downstream model improvement.
- **Liva's own evaluation results.** If Liva has measured the improvement from its training data on external benchmarks, those results would dramatically strengthen the investment thesis.

---

## 11. Founder Interview Questions

1. What specific measurable improvement in speech model quality have you demonstrated with data you have collected versus data labs could obtain elsewhere -- and what benchmark or evaluation did you use to measure it?

2. Walk me through the collection protocol for a recent or hypothetical project: how do you determine which conversational scenarios to collect, who you recruit as speakers, and how you annotate for post-training specifically?

3. Who are your first paying customers, what did they pay, and what did they commission you to deliver?

4. The biggest competitive risk is that model labs build internal data teams as voice AI becomes strategic. What evidence do you have that external sourcing remains cost-competitive or quality-superior to internal builds at the scale labs need?

5. How do you think about the tension between being a services business (high expertise, lumpy revenue) and a data platform business (scalable, recurring)? Where do you see Liva in three years on that spectrum?

6. Your evaluation methodology for conversational quality is potentially more defensible than the data collection itself. How productized is that methodology today, and have any labs paid for evaluation as a standalone service?

7. What is your current data collection capacity -- how many hours of conversational audio can you commission, quality-check, and deliver in a month, and what is the cost structure?

8. The CEO's background is in audio AI research and data collection. What does the CTO bring specifically, and how does the founding team cover the go-to-market and customer success functions needed to land and expand lab relationships?

9. How do you think about synthetic data as a competitive threat or complement? Several labs are experimenting with using their own models to generate training data -- what is your view on the ceiling of synthetic speech data for naturalness post-training?

10. What is your six-month plan coming out of YC, and what milestone would make you confident the thesis is working versus prompting a significant pivot?
