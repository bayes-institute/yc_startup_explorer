# Investment Memo: Sciloop

**Prepared:** August 2026  
**Batch:** YC F25  
**Stage:** Early-stage / Revenue-generating  
**Location:** San Francisco, CA  
**Team Size:** 6  
**YC Partner:** Aaron Epstein

---

## 1. Executive Summary

Sciloop creates expert-level math and physics problems that frontier AI models cannot reliably solve, then sells that data to AI labs for model training and evaluation. Problems are authored by IPhO and IMO medalists -- among the top 0.01% of STEM talent globally. On Sciloop's hardest benchmark tier (OLYMPIAD-M), GPT-5.4 Thinking scores 30.2%, Claude Opus 4.6 scores 23.8%, and Gemini 3.1 Pro scores 22.1%, validating that the dataset is genuinely ahead of current frontier capability. Founded by two MIT students who are International Physics Olympiad medalists with ML research experience at MIT CSAIL, Sciloop is positioned at the intersection of two powerful trends: the insatiable demand for high-quality reasoning training data, and the structural scarcity of human experts capable of producing it. This is one of the strongest founder-market-fit opportunities in the current YC batch.

---

## 2. Company Overview

| Field | Detail |
|---|---|
| Founded | 2025 |
| Batch | YC F25 (Fall 2025) |
| Website | sciloop.dev |
| Tagline | Expert STEM reasoning data for frontier AI labs |
| Status | Active |
| HQ | San Francisco, CA |

Sciloop operates as a data marketplace and production house. It recruits elite STEM talent (Olympiad medalists, Putnam fellows, ICPC finalists) to author original problems and verified solutions, then packages and sells this content to AI labs as evaluation sets, SFT data, RLHF preference data, reward model training data, and custom benchmark design.

---

## 3. Problem and Market Opportunity

**The Problem:** Frontier AI labs -- OpenAI, Anthropic, Google DeepMind, xAI, Meta, and others -- are in an arms race to improve reasoning capability in their models. The limiting factor is no longer compute or architecture; it is high-quality, human-generated training and evaluation data for hard reasoning tasks. Existing benchmarks (MATH, MMLU, GSM8K) have been largely saturated, and new problems must be both correct and novel -- ruling out web-scraped datasets contaminated by model outputs. Writing a genuinely hard, verified, original Olympiad-level problem requires rare human talent measured in thousands globally, not millions.

**The Market Opportunity:** AI labs collectively spend hundreds of millions of dollars annually on data acquisition. Sciloop pays contributors $225 per problem -- a high per-unit rate reflecting scarcity premium. If labs pay $1,000-$5,000 per verified problem (a plausible range for frontier-grade data), margins are compelling. As models improve, the bar for hard enough problems rises, creating a perpetual demand cycle that is also Sciloop's structural moat.

---

## 4. Product and Technology

Sciloop offers four data product types to AI labs:

1. **Reasoning model evaluation sets** -- Olympiad-style and research-grade tasks with controlled difficulty tiers, verified ground truth, and anti-contamination controls.
2. **SFT and post-training reasoning data** -- supervised fine-tuning examples with expert-authored solutions and structured rationales.
3. **Preference and reward modeling data** -- pairwise comparisons with expert adjudication on correctness, novelty, and reasoning depth.
4. **Custom frontier benchmark design** -- bespoke benchmark construction scoped to a lab's specific failure modes and evaluation objectives.

**Benchmark Validation (OLYMPIAD-M):**

| Model | Score |
|---|---|
| GPT-5.4 Thinking | 30.2% |
| Claude Opus 4.6 | 23.8% |
| Gemini 3.1 Pro | 22.1% |
| Deepseek v3.2 Speciale | 12.3% |
| Qwen3.5 Plus | 6.8% |

Publishing this benchmark publicly is a shrewd go-to-market move: it demonstrates data quality directly to potential buyers and generates inbound interest from model teams.

---

## 5. Business Model

Sciloop's revenue model is B2B data licensing to AI labs: ready datasets (curated and available immediately across math, physics, chemistry, biology, CS), custom production (bespoke datasets at a lab's specified domain, difficulty, and format), and ongoing refresh contracts (continuous data supply to prevent benchmark saturation). The business is a high-margin services plus IP licensing hybrid. Variable cost is expert compensation ($225/problem contributor rate); lab pricing is almost certainly a multiple of this. Key tension: unique problems per buyer limits reuse leverage, but shared problems risk benchmark contamination.

---

## 6. Traction and Validation

- Benchmark data showing scores from GPT-5.4, Claude Opus 4.6, Gemini 3.1 Pro, Deepseek, and Qwen indicates active relationships with or data used by major labs.
- Public contributor pay rate ($225/problem) suggests an active contributor network.
- Batch progress indicators on the platform (e.g., 14/25 problems complete in current batch) suggest ongoing production operations.
- Enterprise page with detailed data product specifications suggests active enterprise conversations.
- YC launch: Sciloop: The AI Scientific Researcher.

Inference: The level of product detail, including specific model benchmark scores from frontier models, suggests Sciloop has active relationships with at least some AI labs. No ARR is publicly disclosed, but the company appears to be generating revenue or close to first revenue.

---

## 7. Team

**Bilal Asmatullah -- Co-founder:** MIT (on leave), International Physics Olympiad 2022 medalist, ML research at MIT CSAIL.

**Osman Siddique -- Co-founder and CTO:** MIT CS (on leave), IPhO 2022 medalist (two-time highest national scorer), ML research at MIT CSAIL.

**Assessment:** Exceptional founder-market fit. Both founders are themselves at the top of the talent distribution that Sciloop is trying to recruit -- they are credible to the expert network in a way that no non-Olympiad founder could be. Their ML research background means they understand the buyer (AI labs) technically, not just commercially. Aaron Epstein as YC partner adds relevant data and marketplace expertise.

---

## 8. Competitive Landscape

| Competitor | Positioning | Weakness vs. Sciloop |
|---|---|---|
| Scale AI | Large-scale data annotation and RLHF | Breadth-focused; cannot match depth of expert STEM content |
| Surge AI | Expert human annotation | Not focused on hard reasoning; less domain prestige |
| Turing | Software engineers for AI tasks | Engineering focus; weak in math/physics research depth |
| AoPS / Art of Problem Solving | Problem repository | Not designed for AI training; content contamination risk; no fresh production model |
| Internal lab data teams | Direct in-house creation | Expensive, slow, hard to scale; competing for same talent |
| Epoch AI / research orgs | Benchmark creation | Academic pace; not designed for commercial delivery |

Sciloop's defensibility rests on the prestige of its contributor network (hard to replicate without credibility among Olympiad communities), the quality guarantee of expert verification, and the speed of delivery relative to internal lab teams.

---

## 9. Risks and Mitigants

| Risk | Severity | Mitigant |
|---|---|---|
| AI models eventually generate problems that stump themselves | High (long-term) | This risk is likely 3-5 years out; Sciloop must become a platform before that window closes |
| Customer concentration -- a few large AI labs represent most revenue | High | Early diversification; expand into academic and government evaluation markets |
| Benchmark contamination -- if Sciloop problems leak into training data | Medium-High | Anti-contamination controls and unique-per-buyer production model |
| Contributor quality control -- bad problems degrade reputation | Medium | Expert cross-verification process; peer review among contributors |
| Labs build this capability in-house | Medium | Internal teams are expensive and slow; Sciloop's network and production velocity are structural advantages |
| Pricing pressure from commoditization | Medium | First-mover advantage in credibility with Olympiad communities; network effects |

---

## 10. Investment Thesis

**Bull Case:** Reasoning capability is the primary frontier of AI development in 2025-2026. Every major lab is investing heavily in post-training data to push model performance. The supply of humans who can author genuinely novel, hard, verified problems in math and physics is structurally limited, and Sciloop has built a credible network by having credible founders. If Sciloop can sign 3-5 major lab contracts in the next 12 months, the company could generate multi-million ARR with high margins and strong retention. The benchmark as marketing strategy is clever: it keeps Sciloop top-of-mind for every model team tracking evaluation metrics.

**Bear Case:** The data business is structurally at risk from model self-improvement. If GPT-6 or Claude 5 can reliably author harder problems than humans, Sciloop's value proposition collapses. There is also a concentration risk: losing one or two major lab contracts would materially impair the business.

---

## 11. Verdict / Recommendation

**Rating: Strong Interest -- Prioritize for First Meeting**

Sciloop is one of the most compelling operator-led businesses in the F25 batch. The founders are uniquely credible to their market, the demand signal is strong, and the go-to-market strategy (public benchmark as validation) is sophisticated. The primary risk is timeline: this is a company that is valuable for the next 2-4 years with high certainty, but the long-term defensibility question must be answered by watching how quickly AI self-improvement threatens the human expert premium.

**Pass threshold:** No evidence of active lab relationships despite detailed enterprise page and benchmark data.  
**Invest threshold:** At least one signed lab contract (even pre-revenue pilot), ARR of $500K+ or credible path within 12 months.

---

## 10 Founder Questions

1. What is your current ARR, and how many AI labs are paying customers versus in active pipeline?
2. What does a typical contract look like -- one-time dataset purchase, annual license, or continuous delivery arrangement?
3. How do you prevent benchmark contamination -- what stops a lab from feeding Sciloop's evaluation problems into training data, which would destroy the evaluation signal?
4. You pay contributors $225 per problem. What do you charge labs per problem or per dataset, and what are your gross margins?
5. How many active contributors are in your network today, what is your acceptance rate for applicants, and what is your capacity to scale problem production?
6. The model scores on your OLYMPIAD-M benchmark -- how did you obtain those scores? Do you have formal partnerships with the labs, or did you run the models via API?
7. What happens to your business if OpenAI or Anthropic builds an in-house team of Olympiad medalists rather than buying from you?
8. How are you thinking about expanding beyond math and physics into domains like law, medicine, or economics -- and how do you maintain quality standards in domains where correct is harder to verify?
9. What is your anti-contamination strategy at scale -- unique problems per buyer, watermarking, or something else?
10. What does Sciloop look like in 5 years if AI models can generate Olympiad-level problems autonomously -- do you pivot to a different layer of the value chain, and if so, which one?
