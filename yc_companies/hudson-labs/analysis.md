# Hudson Labs (formerly Bedrock AI) — VC Investment Memo

**Batch:** S21 | **Status:** Active | **Founded:** 2019 | **Team:** 5 | **Location:** Toronto, Canada
**Tagline:** AI-powered equity research software
**Website:** https://www.hudson-labs.com

---

## 1. Industry Reality and Underlying Pain

Equity research at institutional investment firms is a data-intensive, time-critical discipline operating under persistent information asymmetry. Analysts must process hundreds of SEC filings per company per year in addition to screening thousands of issuers for relevant signals. The core problem is not access to data; Bloomberg Terminal, FactSet, and S&P Global have solved data distribution. The problem is interpretation at scale.

Financial language is a specialized dialect. SEC filings are written to satisfy legal disclosure requirements, not to aid comprehension. Management teams strategically bury risk factors, obscure related-party transactions, and soften earnings deterioration through carefully constructed narrative. A generalist LLM trained on web text cannot reliably distinguish the accounting treatment of goodwill impairment from a disclosed legal settlement. It hallucinates specific numbers, misinterprets footnotes, and cannot ground answers in source documents with sufficient precision for investment decisions where errors carry direct financial consequence.

Fraud detection compounds the problem. Corporate fraud is documented in the public record well before it surfaces in stock prices, but identifying it requires reading thousands of pages of filings with specific forensic intent. Quantitative screens catch some signals; qualitative document analysis catches others. No prior tool combined both at scale for practitioners who need verifiable, actionable output.

---

## 2. Why This Problem Deserves a Company Now

Three forces converged around 2019-2022 that made a finance-specific LLM company viable for the first time:

- **Large language models reached functional threshold.** Pre-2019 NLP was insufficient for nuanced financial document parsing. Transformer-based models unlocked reasoning across long documents with domain-specific vocabulary.
- **SEC EDGAR is a legally mandated, machine-readable corpus.** Unlike proprietary data moats in healthcare or legal, all U.S. public company filings are publicly available and structured. This is an unusually clean training corpus available to any company willing to build on it.
- **Institutional investors are data-cost-sensitive and talent-constrained.** A senior analyst costs $300K-$600K all-in annually. If AI can front-load 60-80% of research grunt work, the ROI justification is immediate.
- **Regulators noticed the gap.** Hudson Labs was selected for the OSC/SEC cross-border regulatory sandbox (July 2021), signaling official acknowledgment that AI-assisted financial analysis is legitimate and reducing compliance risk for regulated buyers.

Hudson Labs was founded in 2019, making it among the earliest companies to apply domain-specific LLMs to financial documents.

---

## 3. What Customers Did Before

Before Hudson Labs, institutional analysts used a combination of:

- **Manual filing review:** Spending 4-10 hours per company reading PDFs, using keyword search, and annotating key passages.
- **Bloomberg/FactSet search:** Keyword-based search tools that surface documents but do not interpret them or synthesize across filings.
- **Sell-side research:** Paying for analyst reports from investment banks -- passive, costly, and often conflicted.
- **Specialized forensic services:** Niche providers like Audit Analytics or short-seller research shops. Not scalable or available on-demand.
- **Quantitative signals:** Factor models flagging accounting anomalies (Beneish M-Score, Altman Z-Score) -- useful but pattern-based, missing qualitative forensic dimension.
- **Offshore research teams:** Some hedge funds employed analysts for overnight document review -- expensive, slow, quality-inconsistent.

The before state: either pay a human expert significant money to do slow work, or miss important signals entirely.

---

## 4. Product Mechanics

Hudson Labs operates as a platform with multiple interconnected products targeting the full equity research workflow:

**Co-Analyst:** The core interface -- a conversational AI assistant that answers precise questions about SEC filings. Every answer is grounded in sourced document excerpts, enabling analysts to verify claims before relying on them.

**Forensic Risk Assessment:** A proprietary scoring system that quantifies fraud and accounting manipulation risk across the 10,000+ U.S. issuers in coverage. This converts previously qualitative expert judgment into a structured, comparable signal that can drive screening workflows.

**Market Intelligence:** AI-powered screening combining fundamental financial data with AI-derived qualitative signals -- a hybrid of traditional screeners with LLM-augmented document analysis.

**Co-Analyst Agents:** Autonomous workflows executing multi-step research tasks (e.g., comparing revenue recognition policies across a sector over multiple years) without requiring per-step human input.

**Research Library:** Pre-generated, proprietary deep-dives across the issuer universe, available before an analyst initiates a specific question.

**No Hallucination Guarantee:** Models are trained on publicly available SEC filings via EDGAR, cited sources accompany all claims, and AI guardrails via Guardrails AI and NVIDIA NeMo are implemented. Customer data and prompts are never used to train models. OpenAI is listed as a sub-processor for query processing.

**Coverage:** All U.S. public issuers (10,000+), sourced from S&P Global Market Intelligence and SEC.API.

---

## 5. Key Wedge and Differentiation

**Domain-trained models.** Finance-specific language models outperform general-purpose models on tasks involving GAAP accounting terminology, SEC disclosure conventions, and forensic pattern recognition. The EDGAR training corpus is a defensible data asset.

**The no-hallucination guarantee.** In financial contexts, a hallucinated number or misattributed disclosure is not a minor quality issue -- it is a liability event. By building a product that cites its sources and allows verification, Hudson Labs addresses the single biggest institutional barrier to AI adoption: compliance and fiduciary risk.

**Forensic positioning.** The Forensic Risk Assessment module is unusually differentiated. Short sellers and hedge funds specifically sought out Bedrock AI/Hudson Labs (per Institutional Investor coverage, July 2021), indicating the product generates actionable alpha signals unavailable elsewhere at this price point.

**Early mover regulatory credibility.** Selection for the OSC/SEC cross-border regulatory sandbox is a meaningful validator for regulated institutional buyers.

---

## 6. Customer Profile

**Core (Individual Tier):** Independent analysts, private investors, freelance researchers, or individual contributors at smaller asset managers. At $99/month annual, this is accessible to individuals seeking precision document analysis without enterprise procurement cycles.

**Institutional (Custom Tier):** Hedge funds (particularly long/short equity and forensic-focused strategies), fundamental long-only managers, credit analysts, special situations funds, and activist investors. These buyers care about forensic risk scores, higher usage limits, export capabilities, and dedicated compliance support.

**Early adopters were explicitly short sellers and hedge funds** (per press coverage) -- the buyers who most prize information asymmetry and accuracy found the product worth paying for. This is the most rigorous market test available.

The OSC regulatory sandbox involvement suggests registered investment advisers and brokers are a credible expansion segment as AI compliance risk becomes clearer.

---

## 7. Business Model and Pricing

**Individual/Core Tier:**
- $99/month billed annually (~$1,188/year)
- $119/month billed monthly
- Target: Individual analysts and researchers
- Features: AI search, SEC filing analysis, error-free responses

**Institutional Tier:**
- Custom pricing (enterprise sales)
- Target: Institutional investment teams
- Features: Higher usage limits, export capabilities, dedicated support, forensic risk scores

**Revenue Characteristics:**
- SaaS subscription model -- predictable, recurring
- Low-touch individual tier (self-serve, 14-day free trial for institutional users)
- High-touch institutional tier (book a demo, enterprise sales motion)
- Primary cost variables: S&P Global Market Intelligence licensing fees and OpenAI inference costs

The dual-tier model creates a bottom-up adoption path: individual users generate word-of-mouth and institutional validation, while enterprise contracts drive revenue concentration. The $99/month individual price point is below typical procurement-cycle threshold, enabling grassroots adoption within larger firms.

The business raised $1M in 2021 (Betakit coverage). No subsequent funding rounds appear in public data. Team size of 5 as of 2026 is consistent with a capital-efficient, product-led company.

---

## 8. Competitive Landscape

**Direct competitors:**
- **AlphaSense:** The most direct competitor -- NLP search across financial documents. Valued at ~$4B post-2023 fundraise, broader document coverage (transcripts, news, broker research), but arguably less precise on forensic signals and less differentiated on the no-hallucination claim.
- **Kensho (S&P Global):** Enterprise-grade NLP for financial data, oriented toward data vendors rather than direct analyst workflow tools.
- **Sentieo (now part of Tegus):** Financial document search with annotation workflows. Similar use case, merged into a broader research platform.
- **FactSet/Bloomberg copilots:** Both incumbents have introduced AI assistants. Distribution advantage is enormous but constrained by legacy pricing and generalist additions rather than native AI products.
- **Hebbia, Sanctum AI, Daloopa:** Emerging competitors in financial AI. Hebbia raised $130M in 2024, indicating significant capital entering the space.

**Hudson Labs defensible position:** The forensic/fraud-detection use case is genuinely differentiated. No major competitor leads with forensic risk scoring as a core product. The EDGAR-native training corpus is a defensible data asset that larger players would need to specifically invest to replicate.

**Key risk:** AlphaSense and Bloomberg/FactSet have vastly superior distribution. If they build comparable forensic capabilities, the moat narrows to brand trust and price.

---

## 9. Expansion Path

**Near-term:**
- Deepen Forensic Risk Assessment into a standalone screening product for credit markets (corporate bonds, leveraged loans), where fraud/distress signals are equally valuable.
- Add Canadian and UK public market coverage (natural given Toronto base and regulatory sandbox involvement).
- Build institutional data export/API capabilities to embed scores into portfolio management and risk systems, dramatically increasing switching costs.

**Medium-term:**
- Earnings call transcript analysis with real-time signal generation during results season.
- Proxy statement and governance analysis (founder Kris Bennatti has published on corporate governance -- a direct domain tailwind).
- ESG disclosure analysis as regulatory requirements create new document surface area.

**Long-term:**
- International market expansion: European (ESMA filings), Japanese (EDINET), and emerging market equivalents of EDGAR.
- Workflow integrations with portfolio management systems (Charles River, Aladdin, Enfusion) to embed risk scores into order management.
- Potential to become an AI-native data terminal competitor to Bloomberg/FactSet for fundamental equity investors if forensic signals drive verifiable alpha at scale.

---

## 10. What Is Missing from Public Data

- **Revenue and growth rate:** No ARR, customer count, or growth trajectory disclosed publicly. Critical to assess whether the 2021 raise has compounded into a sustainable business at 5 years post-YC.
- **Institutional customer names:** No named customers increase confidence for new institutional buyers. Reference relationships are essential in this segment.
- **Hallucination rate methodology:** The "no hallucination guarantee" is the central claim, but the definition and methodology are not publicly disclosed.
- **AI architecture specifics:** OpenAI is listed as a sub-processor. Whether this is GPT-4o for general reasoning or a fine-tuned EDGAR-specific model is unclear. A proprietary fine-tuned model would be a meaningfully more defensible moat.
- **Founder team completeness:** Team size of 5 is thin for institutional sales cycles covering product, sales, and customer success simultaneously.
- **Churn data:** At $99/month with a free trial, individual-tier churn could be significant. Institutional retention is the key metric.

---

## 11. Founder Interview Questions

1. You claim a no hallucination guarantee -- what exactly does that mean contractually or technically? Is there a maximum error rate threshold, a refund policy, or a specific citation-based definition of hallucination you test against, and how do you validate the claim at scale across 10,000 issuers?

2. The Institutional Investor article from July 2021 mentions short sellers and hedge funds as early adopters -- five years later, how many institutional customers do you have, what is your net revenue retention, and have any major institutions such as pension funds or large long-only managers adopted the product beyond the short-seller segment?

3. OpenAI appears in your sub-processor list. What portion of your AI stack is proprietary fine-tuning on EDGAR data versus inference via third-party general models, and how does your architecture evolve as general models continue to improve at financial document understanding on their own?

4. Kris Bennatti built expertise in corporate governance and accounting, and Suhas Pai is described as your Privacy and Security Officer -- who is leading sales and customer success, and how are you structuring institutional sales cycles with a team of five?

5. AlphaSense raised at approximately a $4 billion valuation in 2023. What specific use cases do your institutional customers tell you they cannot accomplish in AlphaSense that they can accomplish in Hudson Labs, and where do you see the clearest willingness-to-pay differentiation?

6. You were founded in 2019, raised $1M in October 2021, and appear to have a team of five as of 2026. Have you raised additional capital since 2021, and if not, are you profitable or near-profitable on the existing revenue base?

7. The Forensic Risk Assessment product quantifies fraud risk across U.S. issuers -- what is the empirical track record of the model? Can you share backtested precision/recall on known fraud cases, and are there documented instances where the model flagged a company that subsequently experienced a fraud event?

8. Your current coverage appears limited to U.S. public issuers via EDGAR. What is the technical and licensing complexity of expanding to Canadian SEDAR or European ESMA, and is international expansion in the near-term roadmap?

9. The dual-tier pricing structure suggests you want both individual self-serve users and institutional clients. Do individual users convert to institutional plans, and is the individual tier primarily a growth funnel or a meaningful revenue contributor in its own right?

10. The biggest risk is that Bloomberg, FactSet, or a well-funded competitor like Hebbia builds a comparable forensic risk product with superior distribution. What is the specific technical or data moat that would make replication costly even for a well-resourced competitor, and how much of it depends on proprietary model training versus superior UX and institutional trust?
