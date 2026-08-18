# Investment Memo: LLM Stats

**Batch:** S25 | **Stage:** Pre-seed / Early | **Team:** 2 | **Location:** New York City, NY
**Category:** AI Infrastructure -- Independent LLM Evaluation and Benchmarking

---

## 1. Industry Reality and Underlying Pain

The AI model market has a trust and signal problem. As of mid-2026, over 300 distinct LLMs are publicly available through commercial APIs, with new releases or updates arriving weekly. Developers, enterprises, and researchers trying to choose the right model face a hopelessly fragmented information landscape: each lab publishes its own benchmark results, each using a different subset of evaluations, often cherry-picked for favorable presentation. Leaderboards hosted by model labs are inherently conflicted -- a lab does not publish a benchmark on which its model performs poorly.

The deeper problem is benchmark contamination. Models trained on internet data increasingly perform well on published benchmarks not because they reason better but because benchmark questions appear in their training corpus. MMLU, HumanEval, GPQA, and most classical benchmarks are now effectively training artifacts for frontier models, rendering the scores misleading as measures of generalization. Yet these contaminated benchmarks remain the primary evaluation tool used by most practitioners choosing between models.

The result is that buyers making significant decisions -- which model to build their product on, which to use for a regulated task, which to evaluate for cost-performance tradeoffs at scale -- lack trustworthy independent evaluation data. This is a market failure that exists because no independent third party has the scale and methodology to fill the gap credibly.

---

## 2. Why This Problem Deserves a Company Now

**The model count explosion makes comparison intractable.** At 10 models, practitioners could test each themselves. At 300+, systematic independent tracking becomes essential infrastructure. The LLM market is growing faster than any individual practitioner's capacity to evaluate.

**Contamination has reached a crisis point.** The research community is increasingly vocal that published benchmark scores at the frontier are noise, not signal. Independent contamination-proof benchmarks are not a nice-to-have -- they are necessary for meaningful evaluation. LLM Stats' explicit focus on contamination-proof evaluation addresses the precise moment the industry recognizes this as the core evaluation problem.

**Enterprise AI adoption demands third-party validation.** Enterprises deploying LLMs in production for consequential tasks (legal document review, financial analysis, medical coding) face procurement and audit requirements that internal evaluation cannot satisfy. An independent evaluation standard is a compliance and vendor selection tool, not just a developer resource.

**Prior art validates the market.** The 500K MAU that the founder built at LLM-Stats.com before the YC application demonstrates genuine organic demand for independent LLM comparison data. The audience exists; the question is whether it can be monetized and whether the evaluation methodology can be differentiated from freely available alternatives.

---

## 3. What Customers Did Before

Practitioners making model selection decisions before LLM Stats had four inadequate options:

- **Lab-published benchmarks:** Fast and comprehensive in coverage but methodologically conflicted. Labs selectively publish results and design evaluations to favor their models.
- **Hugging Face Open LLM Leaderboard:** Widely used, community-maintained, but contamination-prone and limited to open-weight models. Does not cover API-accessible proprietary models comprehensively.
- **HELM (Stanford):** Academic benchmark framework with rigorous methodology but slow update cadence (months between major evaluations) and limited coverage of newly released models.
- **Internal testing:** Teams built their own eval harnesses and ran models against proprietary test sets. This is expensive, requires ML engineering time, and produces results that are not comparative across organizations.

None of these options provided a real-time, independent, contamination-resistant, comprehensive comparison of 300+ commercial models with both benchmark intelligence scores and live API performance metrics (speed, cost, latency).

---

## 4. Product Mechanics

LLM Stats operates as a multi-layered evaluation and comparison platform:

**The Leaderboard:** A real-time ranking of 300+ models using a composite LLM Stats Score derived from published benchmark results and live API metrics. The score is designed to be comparable across models regardless of lab affiliation. Models are filterable by use case (coding, writing, research, image generation), context window, price, and speed.

**Independent Benchmarks (ZeroEval):** The company runs its own evaluations designed to be contamination-proof -- questions and tasks not present in training data. This is the core differentiating asset. The YC launch for "ZeroEval" frames it as infrastructure for self-improving agents, suggesting the evaluation is dynamic or adaptive.

**Live API Metrics:** Beyond benchmark scores, LLM Stats tracks real-time API performance -- tokens per second output speed, latency, availability -- providing operational data that static benchmarks miss. This is practically valuable for teams making deployment decisions.

**Playground:** A free multi-model playground where users can test models directly, which serves as both a distribution mechanism and a data collection mechanism for performance measurement.

**Model Comparison Tool:** Side-by-side comparison of any two models on benchmark scores, pricing, context windows, and speed -- the core decision-support tool for model selection.

---

## 5. Key Wedge and Differentiation

LLM Stats' primary wedge is independent contamination-proof evaluation methodology combined with comprehensive coverage. The key differentiation factors:

- **Contamination resistance:** Classical benchmarks are compromised at the frontier. LLM Stats' ZeroEval initiative is positioned as the solution -- fresh, dynamically generated evaluation tasks that models cannot have memorized. If this methodology is rigorous, it becomes the most trusted signal in model selection.
- **Comprehensive commercial coverage:** Unlike Hugging Face (open-weight focused) or HELM (slow cadence), LLM Stats tracks all major commercial APIs in real time. This is practically more useful for teams selecting production models.
- **Live performance data:** Latency and throughput data alongside benchmark scores creates a unified view that no other public resource provides.
- **500K MAU head start:** The organic audience validates product-market fit and provides a distribution advantage that a new entrant would need significant marketing spend to replicate.

The Achilles heel of the wedge: independent evaluation methodology credibility must be earned over time and defended rigorously. Any perception of methodological bias or conflicts of interest (receiving payment from labs) would destroy the core asset.

---

## 6. Customer Profile

**Primary free user:** ML engineers, developers, and researchers selecting models for projects. These are the 500K MAU -- technically sophisticated, high intent to buy or recommend tools, influential in organizational procurement decisions.

**Paid enterprise customer:** Enterprise AI teams and technical buyers at companies deploying LLMs in production. These teams need defensible, third-party evaluation data for vendor selection and ongoing monitoring. Likely buyers: heads of AI at mid-to-large enterprises, ML platform teams, and technology sourcing functions.

**Secondary customer:** The labs themselves. There is a tension here -- labs are both the subjects of evaluation and potential customers for detailed performance analysis, certification, or visibility programs. This creates a monetization opportunity but also a conflict-of-interest risk that must be managed carefully.

**Research community:** Academic AI researchers are heavy users of benchmarking infrastructure. This segment drives citation and credibility but has low willingness to pay.

---

## 7. Business Model and Pricing

LLM Stats' business model is not publicly articulated. Based on the product and comparable businesses (G2, Forrester, Gartner), plausible monetization paths include:

**API access and data licensing:** Enterprises paying for programmatic access to benchmark data, API performance metrics, and model comparison data. This mirrors how financial data providers sell index and market data.

**Enterprise subscriptions:** Teams paying for features beyond the free leaderboard -- custom benchmarks against proprietary tasks, model monitoring dashboards, procurement reports. This is the most defensible recurring revenue model.

**Lab partnerships:** Labs paying for detailed analysis, certification programs, or sponsored benchmark tracks. This is high-risk for credibility if not managed carefully.

**Consulting and custom evaluations:** Running bespoke evaluation programs for enterprises that need to test models against domain-specific tasks (legal, medical, financial).

The current product appears to be primarily free with audience-building as the priority. Monetization is likely the immediate next challenge.

---

## 8. Competitive Landscape

**Hugging Face Open LLM Leaderboard:** The most widely referenced community resource. Open-weight focused, contamination concerns, slower update cadence. LLM Stats is more comprehensive and commercially oriented.

**Artificial Analysis:** Similar independent API performance benchmarking (speed, cost, latency). Strong on operational metrics, less focused on intelligence benchmarking. Most comparable direct competitor.

**HELM (Stanford) and BIG-Bench:** Academic evaluation frameworks. Rigorous but slow. Not focused on commercial practitioners.

**Epoch AI and Metaculus:** AI progress tracking with some benchmarking. Different focus (long-term progress tracking vs. practitioner model selection).

**Individual lab leaderboards:** Conflicted and fragmented. Exist but are not trusted as independent.

**Vellum AI and Langfuse:** LLM observability tools that help teams evaluate models on their own tasks. Complementary rather than directly competitive -- they help teams run their own evals, LLM Stats provides industry-wide baselines.

LLM Stats is not the only entrant in this space, but the combination of scale (300+ models), independence, live metrics, and contamination-proof methodology is not fully replicated by any single competitor.

---

## 9. Expansion Path

**Near term:** Productize the enterprise data offering. Convert some fraction of the 500K MAU into paying customers through API access, advanced filtering, or custom evaluation services.

**Medium term:** Build out ZeroEval as an industry standard. If contamination-proof benchmarking becomes the accepted methodology, LLM Stats becomes the certifying body -- a powerful and defensible position analogous to what Moody or S&P are in credit rating.

**Longer term:** Expand evaluation coverage beyond LLMs to multimodal models, AI agents, and specialized models (code, voice, vision). As AI models proliferate into specialized domains, the evaluation infrastructure need expands proportionally.

**Community flywheel:** The 500K MAU is an asset that can be leveraged through a community-driven evaluation program -- practitioners submitting domain-specific benchmarks, building a collective evaluation corpus that grows faster than any single organization could assemble.

---

## 10. What Is Missing from Public Data

- **Revenue and monetization status.** No disclosed revenue, pricing, or paying customers. The business is currently audience-first; whether the audience converts to revenue is the central unknown.
- **ZeroEval methodology details.** The contamination-proof claim is the core differentiation, but the specific methodology -- how tasks are generated, validated, and kept fresh -- is not publicly documented. Without this, the claim cannot be independently assessed.
- **Accuracy and reliability of the composite score.** How is the LLM Stats composite score computed, how stable is it, and how does it correlate with user-reported task performance? This is undisclosed.
- **Business model decision.** LLM Stats has not publicly committed to a monetization path, which makes the financial model speculative.
- **Conflict-of-interest governance.** How the company handles potential payments from labs -- whether directly or through advertising -- is not disclosed. This governance structure is critical to maintain evaluation independence.
- **Team capacity.** Two founders running evaluations on 300+ models while building a platform and business development function is an enormous operational load. How this scales is unclear.

---

## 11. Founder Interview Questions

1. ZeroEval is positioned as contamination-proof benchmarking -- walk me through the specific methodology. How do you generate tasks that are verifiably absent from training data, and how do you keep the benchmark fresh as models update?

2. You built 500K MAU organically before YC. What is the user profile of those visitors -- who are they, what decisions are they making with the data, and what feature would they pay for that they cannot get for free today?

3. Artificial Analysis occupies a similar position on API performance benchmarking. How do you think about the overlap and differentiation from them specifically -- and in your conversations with users, do they use both or choose between you?

4. The credibility of an independent evaluation lab depends entirely on perceived independence. How do you plan to monetize without creating conflicts of interest -- specifically, will labs ever be able to pay you for anything, and if so, how do you govern that?

5. The composite LLM Stats Score is central to your product. Walk me through how it is computed, what weights you assign to which dimensions, and how you handle the fact that different use cases have very different optimal model choices.

6. What is your revenue model decision? Enterprise API subscriptions, custom evaluations, data licensing -- which do you prioritize first and why, and what is your pricing hypothesis?

7. Jonathan's background at Datadog's LLM observability team is interesting -- how does that experience inform your approach to live API metrics specifically, and are there customers from that network who have validated a willingness to pay?

8. The hardest part of running an independent evaluation lab at scale is keeping up with the model release cadence. How long does it take you to add a newly released model to the leaderboard, and what is your process for ensuring data quality?

9. If a major lab (OpenAI, Google, Anthropic) decided to build a genuinely independent public benchmark to establish market trust, how would that affect your position -- would it validate the market or displace you?

10. Two people running evaluations on 300+ models is a remarkable operational constraint. What does your team look like in 12 months, and what is the highest-leverage hire you need to make first?
