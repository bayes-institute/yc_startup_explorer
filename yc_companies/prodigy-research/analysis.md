# Investment Memo: Prodigy Research

**Batch:** YC S26
**Stage:** Pre-seed / Seed
**Sector:** AI, Quantitative Finance, Reinforcement Learning
**Location:** San Francisco, CA
**Team Size:** 2
**Website:** https://prodigy.markets

---

## 1. Executive Summary

Prodigy Research is a frontier AI trading research lab building the world's best foundation model for quantitative finance. In just two months of live trading, its system delivered +108% returns on delta-neutral strategies while major indices were flat or down. The founders carry rare, elite-level pedigree: one trained Gemini 3.1 Pro at Google DeepMind and built strategies generating over $3B annually at Jane Street; the other shipped AI models to billions of users at Apple and Salesforce. This is a high-conviction, high-risk bet at the intersection of state-of-the-art AI research and one of the most competitive industries on Earth.

---

## 2. The Problem

Quantitative trading is winner-take-most. The firms that win -- Jane Street, Citadel, Two Sigma -- do so through compound advantages in proprietary data, talent, and infrastructure accumulated over decades. Generalist AI models are not trained on financial reasoning tasks and perform poorly on trading-specific benchmarks. The signal space in financial markets is vast, temporal, and adversarial, making it ill-suited to static, rule-based quant strategies. No publicly available, purpose-built foundation model for quantitative finance exists.

---

## 3. The Solution

Prodigy trains a proprietary foundation model from the ground up specifically for quantitative trading and financial reasoning, paired with an agent harness that executes live trades. Key claims:

- Outperforms Claude Fable and GPT-5.6 Sol on trading and financial-reasoning benchmarks.
- In live trading, the AI quant trader beats a 90th-percentile Jane Street trader.
- +108% return in two months via delta-neutral strategies, with zero down weeks.
- Rigorous, comprehensive risk controls embedded from inception.

The approach is not prompt-engineering on top of existing LLMs -- it is bespoke model training with reinforcement learning on financial data, representing a genuine technical moat if the claims hold.

---

## 4. Product and Technology

The core IP is a foundation model pre-trained and fine-tuned on financial data and market dynamics, then reinforced through live trading outcomes (RL applied to realized PnL). The agent harness wraps the model in execution logic, risk management, and market microstructure awareness.

Key differentiators:
- Purpose-built for finance, not adapted from a general-purpose model.
- State-of-the-art on domain-specific benchmarks vs. frontier general models.
- Delta-neutral strategy design isolates alpha generation from broad market beta.
- Continuous model improvement via live trading feedback loop.

---

## 5. Market Opportunity

- Global equities market capitalization exceeds $150 trillion.
- Average daily volume in U.S. equities growing more than 40% annually.
- Trading firms collectively generated hundreds of billions in profit in 2025.
- Jane Street alone is on track for a $64 billion revenue run rate in 2026.

TAM depends on business model. As a prop trading firm, capacity is AUM-constrained. As a technology licensor to the $4.5 trillion global hedge fund industry and multi-trillion dollar asset management sector, the ceiling is uncapped. Either path points to a multi-billion dollar opportunity at scale.

---

## 6. Business Model and Monetization

Current business model is not explicitly disclosed, but live trading evidence suggests proprietary trading is the immediate mode. Likely revenue paths:

- **Prop trading:** Grow internal capital base; profit is return on capital deployed.
- **External fund / managed accounts:** 2-and-20 fee structure on outside capital.
- **Technology licensing:** License the foundation model or strategy engine to institutional clients.
- **Hybrid:** Operate internally while licensing to non-competing verticals or geographies.

Software licensing generates near-100% gross margins. Prop trading margins are the return on capital itself. Both paths are capital-efficient relative to traditional financial services infrastructure.

---

## 7. Traction and Metrics

- +108% return in approximately two months on delta-neutral strategies.
- S&P 500 +0.6% and NASDAQ -3.5% during the same period.
- Zero down weeks since inception of live trading.
- Model benchmarks: outperforms Claude Fable and GPT-5.6 Sol on financial reasoning tasks.
- Live trading: beats a 90th-percentile Jane Street trader by internal benchmarking.

Caveat: Two months is an extremely short track record. Statistical significance of alpha requires far more data across multiple market regimes. These claims are extraordinary and demand independent verification.

---

## 8. Competitive Landscape

| Competitor Type | Examples | Their Moat |
|---|---|---|
| Elite quant funds | Jane Street, Citadel, Two Sigma | Decades of proprietary data, talent, infrastructure |
| AI-native trading | Numerai, WorldQuant | Crowdsourced models, global quant network |
| General AI labs | Anthropic, OpenAI | General-purpose models, not finance-specific |
| Fintech AI analytics | Kensho, AlphaSense | Data and analytics, not direct trading execution |

Prodigy's differentiation: a purpose-built foundation model built by founders who have operated at the pinnacle of both elite quant trading and frontier AI model training. No other YC-backed company combines deep quant trading execution experience with frontier AI research capability at this level.

---

## 9. Team

**Michael Wang -- Founder / CEO**
Senior Researcher at Google DeepMind, where he trained and shipped Gemini 3.1 Pro (products with 2B+ monthly users). Before DeepMind: a Series 57-licensed quant and securities trader at Jane Street, built strategies generating over $3 billion annually, grew a small desk to one of the firm's most profitable. BA Computer Science, UC Berkeley.

**Yuhua Wang -- Founder / CTO**
Shipped AI models and agents at Apple to billions of users globally. Prior to Apple: built Salesforce's flagship AI platform handling hundreds of millions of requests per day.

Assessment: An exceptional founding team. Michael Wang has the rare combination of elite quant trading (Jane Street) and frontier AI research (DeepMind) -- a pairing that barely exists in the world. Yuhua Wang provides production-scale AI infrastructure depth. Two-person concentration is a risk, but these two cover model research, trading strategy, and infrastructure -- the three things that matter most for this business.

---

## 10. Risks and Key Concerns

**Short track record:** Two months of live trading is insufficient to establish statistical significance of alpha. Markets cycle; strategies that work in one regime can fail catastrophically in others.

**Alpha scalability:** As AUM grows, market impact erodes edge. Delta-neutral strategies face diminishing marginal returns as position sizes increase.

**Regulatory exposure:** Autonomous AI trading carries increasing SEC, FINRA, and CFTC scrutiny. Registration and disclosure requirements depend heavily on chosen business model.

**Team concentration:** Two founders is a speed advantage but a continuity risk. Aggressive recruiting by Jane Street or Citadel poses existential risk to the organization.

**Benchmark methodology:** "Beats a 90th-percentile Jane Street trader" is an extraordinary claim with unclear methodology. Jane Street traders do not publish performance data.

**Model risk:** Foundation model failures in production can manifest as correlated losses across many positions simultaneously. Behavior in tail risk scenarios is untested.

**Competitive response:** Jane Street, Citadel, and Millennium have large AI research divisions with vastly greater resources. If Prodigy proves the thesis, incumbents will respond aggressively.

---

## 11. Investment Thesis

Prodigy Research is a rare company: world-class AI research capability applied to one of the highest-value problems in quantitative finance, by founders who have operated at the pinnacle of both fields. The two-month live trading track record is compelling if it holds across longer horizons and varied market regimes.

The bull case is exceptional: consistent AI-generated alpha in financial markets is worth tens of billions. Even a small persistent edge applied at scale across a multi-trillion dollar market builds a generational firm.

The bear case is sobering: alpha decays, markets adapt, incumbents have unlimited resources, and two months of returns do not constitute a sustainable business.

**Verdict:** High-conviction research-stage bet suitable for investors with genuine tolerance for short track records in exchange for exceptional founder quality and a uniquely large TAM. Requires close monitoring of trading performance over the next 6-12 months to validate the core alpha thesis before material capital deployment.

---

## 10 Questions for the Founders

1. **Track record methodology:** How is the +108% computed -- on what capital base, which instruments, and what is the Sharpe ratio and max drawdown over the period? Can you provide an audited or independently verified performance report?

2. **Business model decision:** Are you primarily a prop trading firm, fund manager, or technology licensor? Have you decided, and what are the regulatory and capital-structure implications of each path?

3. **Alpha capacity:** At what AUM level does your current strategy begin to experience significant market impact? What is your capacity estimate for the current strategy suite?

4. **Model architecture:** What is the core technical innovation relative to fine-tuning a general frontier LLM on financial data? How much of the measured performance is attributable to the model versus the risk and execution system?

5. **Data moat:** What training data underpins the model, and how do you prevent a well-resourced quant fund from replicating your dataset and training procedure within 12-18 months?

6. **Risk framework:** Describe your risk management architecture. What are your hard limits -- max drawdown, max position size, VaR -- and how have they been stress-tested in adverse conditions?

7. **Regulatory posture:** Have you engaged securities counsel regarding your trading activities? Under what registration status or exemption are you currently operating?

8. **Talent strategy:** Who are your first three hires, and how do you plan to compete with quant firms offering $500K+ all-in compensation packages for the same candidate profiles?

9. **Competitive durability:** As general-purpose models improve on financial tasks, how does your moat evolve? Is it the training data, the RL regime, the agent harness, or proprietary execution infrastructure?

10. **Founder commitment:** Given that both of you could return to Jane Street or DeepMind tomorrow, what is your long-term commitment to Prodigy through a prolonged drawdown or underperformance period?
