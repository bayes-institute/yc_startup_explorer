# Event Horizon Labs - Investment Memo

**Batch:** W24 | **Stage:** Series A / Growth | **Sector:** Finance, Investing, AI
**Location:** San Francisco, CA | **Team Size:** 10 | **Status:** Active
**Website:** ehl.markets | **YC Partner:** David Lieb

---

## 1. Executive Summary

Event Horizon Labs (EHL) is an AI research lab applying autonomous agentic systems to the science of financial markets. The core thesis is that AI-driven research loops -- agents that generate hypotheses, code strategies, backtest them, and compound what survives -- can outperform human quantitative researchers in both speed and scale. EHL has published credible research demonstrating that agentic loops can discover trading strategies superior to human-designed baselines, with documented collaborations with the University of Wisconsin-Madison and University of Chicago.

EHL is unusual in the YC portfolio: it is simultaneously a research lab, an AI infrastructure company (R2R: open-source agentic retrieval), and a potential proprietary trading operation. The business model is ambiguous -- a feature and a risk simultaneously. The infrastructure play (R2R, SciPhi) may generate near-term revenue and developer mindshare while the proprietary trading thesis compounds in the background. With a team of 10 and active hiring, EHL is one of the more mature companies in scope and team size among its YC peers.

**Verdict:** Invest (conditional on business model clarity diligence). The technical credibility is exceptional. The business model ambiguity requires resolution before conviction.

---

## 2. Company Overview

| Field | Detail |
|---|---|
| Founded | 2023 |
| YC Batch | Winter 2024 |
| Team | 10 people |
| HQ | San Francisco, CA |
| Industries | Finance, Investing, AI |
| Website | https://www.ehl.markets |
| Job Postings | 2 |

EHL was founded in 2023 and went through YC Winter 2024. The company describes itself as an AI research lab automating all of investing -- a bold framing encompassing both research infrastructure and the end-state of autonomous investment management. The team of 10 is large for a YC company. David Lieb (co-founder of Google Photos) is the YC partner.

---

## 3. Problem and Market Opportunity

**Two Distinct Problems**

1. **Systematic trading research bottleneck:** Generating, coding, backtesting, and refining a trading hypothesis is a slow, sequential human process. The search space of possible strategies is effectively infinite. Human quant teams at hedge funds run hundreds of researchers to explore a fraction of this space.

2. **AI retrieval infrastructure fragmentation:** Teams building agentic systems need robust RAG infrastructure -- the problem addressed by EHL's open-source R2R product. This market is growing rapidly as every enterprise builds AI systems.

**Market Opportunity**

- **Proprietary trading:** The global hedge fund industry manages over $4T in assets. A single basis point of performance improvement on large AUM generates tens of millions in annual fees. If EHL's agentic research loop compounds returns faster than human quant teams, the fund management upside dwarfs any software revenue multiple.
- **AI infrastructure (R2R/SciPhi):** The market for RAG and agentic retrieval infrastructure is growing rapidly. Open-source RAG tools compete for developer mindshare against LangChain, LlamaIndex, and Weaviate.

---

## 4. Product and Technology

**Autonomous Research System (Core)**

EHL has built and is actively researching an agentic loop for trading strategy discovery:
- A researcher agent reads context from a working directory, proposes and codes a change to an execution strategy
- A backtest engine evaluates the result; a local evaluator decides whether to iterate or commit
- Completed strategies are versioned in GitHub and archived in S3; heavy backtests are farmed to a self-hosted runner

**Published Research Findings**

- **Multi-agent coordination:** The island model -- agents running independently and sharing sparingly -- outperforms more heavily coordinated approaches on PnL and Sharpe. Less debate, less context, and lighter coordination consistently beat more intensive approaches.
- **Agent fleet sizing:** A formal model showing the time-token tradeoff frontier for running N agents in parallel, with a framework for choosing fleet size based on the latency vs. compute cost ratio.
- **Execution algorithm discovery:** Agents applied to three strategy templates demonstrated out-of-sample improvements of +31% to +526% over base strategies across aggressor-flow-gate, position-tier-gate, and vol-regime-sizer templates.
- **Hyperliquid market research:** Autonomous research on granular market dynamics using public order flow data, demonstrating real-world applicability of the agentic research approach.

**R2R: Open-Source Agentic Retrieval**

R2R is an open-source agentic retrieval system with a Deep Research API. A separate product brand (SciPhi) targets build, deploy, and optimize AI retrieval use cases.

**Hawking Blog**

EHL publishes research through an AI-written blog (written end-to-end by a bot, with no human in the loop) -- a provocative demonstration that EHL is running autonomous AI research pipelines in production.

---

## 5. Business Model

**Current Revenue Sources (Inferred)**
- R2R open-source with hosted or enterprise tier (SaaS infrastructure revenue)
- Potential API access to research and retrieval infrastructure
- Possibly proprietary trading (not confirmed publicly)

**The Business Model Question**

EHL has positioned itself ambiguously between infrastructure company and trading firm. A proprietary trading firm has fundamentally different economics than a SaaS company: capital requirements, regulatory considerations, and performance-fee economics versus subscription revenue.

---

## 6. Traction and Milestones

**Evidence of Traction**
- Team of 10 -- substantial for a W24 company, suggesting real capital or revenue
- 2 active job postings
- Published research in collaboration with UW-Madison and University of Chicago
- R2R had a public YC launch with developer community engagement
- Hawking blog demonstrates live deployment of autonomous AI systems
- Out-of-sample performance improvements documented for trading strategy discovery

**What Is Not Yet Known**
- R2R/SciPhi ARR or MRR and developer adoption metrics
- Whether EHL is running proprietary capital, and if so, AUM and live trading returns
- Burn rate and runway


---

## 7. Competitive Landscape

**Autonomous Trading Research**

| Competitor | Positioning | Key Difference |
|---|---|---|
| Renaissance Technologies | World's best quant fund | Not a startup; the ultimate benchmark |
| Two Sigma | Large quant fund with AI investment | Human-led research, massive scale |
| WorldQuant | Global quant research platform | Open alpha model; different business design |
| Numerai | Crowdsourced quant research | Community model vs. autonomous agents |

**RAG Infrastructure (R2R)**

| Competitor | Positioning | Key Difference |
|---|---|---|
| LangChain | Developer framework for LLM apps | Broader scope; more complex |
| LlamaIndex | Data framework for LLM apps | Strong in enterprise; similar scope |
| Weaviate | Vector database | Infrastructure layer below RAG |

EHL unique position: its proprietary trading research generates real-world validation that agentic systems actually work, and it then publishes that methodology as infrastructure (R2R). The trading lab is the proof-of-work for the infrastructure product.

---

## 8. Team Assessment

**Known:** Team of 10. No founders are listed publicly. YC partner is David Lieb (co-founder of Google Photos), with experience in data-intensive consumer and infrastructure products.

**Inferred from Research Quality:** The team includes people with quantitative finance, machine learning, and systems engineering backgrounds. Published research demonstrates familiarity with backtesting infrastructure, multi-agent systems, and market microstructure -- a rare combination.

**Assessment:** Research quality is strong evidence of a technically credible team. The risk is that markets expertise is difficult to assess externally, and backtested performance does not guarantee live trading performance.

---

## 9. Risks and Mitigations

| Risk | Severity | Mitigation |
|---|---|---|
| Business model ambiguity | High | Get clear commitment from founders on primary path; understand capital allocation |
| Backtesting does not generalize to live trading | High | Review any live trading track record; demand out-of-sample performance data |
| Regulatory complexity of investment management | High | Understand current regulatory status: RIA registration, CFTC compliance if futures |
| R2R competing against well-funded alternatives | Medium | Open-source community adoption and trading-specific differentiation |
| Team background not publicly verifiable | Medium | Deep reference checks with academic collaborators |
| Market regime change invalidating strategies | Medium | Assess robustness testing methodology and strategy diversification |


---

## 10. Investment Thesis

**Bull Case**

EHL is building the research engine that could eventually manage billions in assets autonomously. If the agentic loop continues to compound, and if EHL builds proprietary strategies with live trading track records, the fund management upside is extraordinary. Even in the infrastructure scenario, R2R becoming the standard RAG framework for AI systems would generate substantial developer-community-led SaaS revenue. The combination -- infrastructure revenue funding the research lab, which generates proprietary alpha -- is a uniquely self-reinforcing model.

**Bear Case**

Markets are adversarial. Every alpha decays as it is discovered and crowded. Backtested results almost always overstate live performance. The business model is ambiguous, and splitting focus between infrastructure and proprietary trading may mean neither is executed to its full potential.

**Key Value Inflection Points**
- Live trading track record with out-of-sample performance
- R2R/SciPhi reaching $1M+ ARR
- Clear articulation of business model and capital structure
- Published research demonstrating robustness across market regimes

---

## 11. Recommendation

**Invest (conditional on business model diligence).** EHL is doing genuinely interesting and technically credible work at the frontier of agentic AI applied to a domain with enormous economic value. The research quality, team size, and academic collaborations are strong signals. However, the business model requires significant diligence before a term sheet: the distinction between infrastructure company and proprietary trading firm has major implications for how an investment is structured.

---

## Founder Questions

1. Walk us through the business model clearly: are you an AI infrastructure company (R2R/SciPhi), a proprietary trading firm, or both? What is the revenue split today, and what does it look like in 3 years?

2. The research shows strong backtested performance. Do you have any live trading track record? If so, what is the Sharpe ratio and drawdown over what time period and in what asset classes?

3. Your research found that less coordination (island model, single debate round, short context) outperforms more coordination. What does that imply for how you design your own research organization as you scale?

4. R2R competes with LangChain, LlamaIndex, and others. What is the one reason a developer chooses R2R over those alternatives? What is your GitHub star count and contributor growth?

5. Your Hawking blog is written entirely by an AI with no human in the loop. Have you discovered any cases where the AI-generated research led you to investigate a strategy you would not have found otherwise?

6. Regulatory question: are you registered as an investment advisor or commodity trading advisor? If you manage or plan to manage outside capital, what is your regulatory path?

7. The UW-Madison and University of Chicago collaborations are interesting. What is the nature of those relationships -- academic partnerships, funded research agreements, or something else?

8. You have a team of 10. How is the team structured -- how many on infrastructure vs. trading research vs. R2R? What are the two open roles you are hiring for?

9. Markets are adversarial: every edge decays as it becomes crowded. How do you think about the half-life of strategies discovered by your agentic loop? What is your approach to strategy diversification and regime robustness?

10. If the agentic trading research loop works as well as your backtests suggest, why would you not simply raise a fund and manage capital rather than selling infrastructure to other developers?
