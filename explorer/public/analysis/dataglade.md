# Investment Memo: Dataglade

**YC Batch:** W23 | **Stage:** Active | **Location:** New York City, NY | **Team:** 2
**Tagline:** The smart way to research stocks

---

## 1. Executive Summary

Dataglade is an AI-powered financial research platform that generates cited, data-backed company analyses and financial models for any public company, targeted at hedge funds, wealth managers, and fintechs. The company claims to inform over $1 billion in daily trading activity with a proprietary financial data warehouse that serves as the authoritative source underlying all AI-generated analysis. Founded by Ash Rai -- who founded and ran a hedge fund from his freshman dorm room at Vanderbilt, reaching $1M AUM before age 20, becoming the country's youngest registered investment advisor -- and Patrick Higgins, a technical co-founder. Dataglade is attacking the financial data terminal market, historically dominated by Bloomberg (estimated $6B+ in annual revenue) and FactSet, with an AI-native product that delivers insight faster and more affordably than legacy incumbents.

---

## 2. Company Overview

| Field | Detail |
|---|---|
| Company | Dataglade |
| Founded | 2022 |
| Batch | YC W23 |
| Headquarters | New York City, NY |
| Team Size | 2 |
| Website | dataglade.com |
| YC Group Partner | Jared Friedman |
| Founders | Ash Rai (CEO), Patrick Higgins |
| Social | Twitter, Facebook, LinkedIn active |

Dataglade went through YC W23 and has been operating for approximately 3-4 years. The company has maintained a small team of 2, suggesting either a highly capital-efficient business with strong margins or a business still searching for its commercial scale model. The claim that the platform informs $1B+ in daily trades is a significant external validation metric, though it requires careful interpretation.

---

## 3. Problem & Market Opportunity

**The Problem**

Equity research and stock analysis is one of the most time-intensive workflows in finance. A buy-side analyst at a hedge fund or wealth management firm typically spends:

- 2-4 hours manually reviewing SEC filings (10-K, 10-Q, 8-K) for a single company
- Additional hours building or updating financial models in Excel
- More time synthesizing news, management commentary, and competitor data
- Doing this across a portfolio of dozens to hundreds of positions

The Bloomberg Terminal -- the gold standard for professional financial data -- costs $24,000 per seat per year, requires significant training, and presents data in a raw, uninterpreted format that still requires substantial analyst time to synthesize. FactSet, Refinitiv, and Morningstar have similar limitations and similar price points.

The core gap: financial data exists in abundance, but turning that data into actionable investment insight remains a labor-intensive human process.

**The Market**

The financial data and analytics market is estimated at $35-40B globally, growing at approximately 8% annually. Bloomberg alone holds a dominant position at ~$6B in terminal revenue. The addressable market for Dataglade includes hedge funds (9,000+ globally), registered investment advisors (15,000+ in the US), wealth management firms and family offices, and fintech companies building investment products. Even capturing 1% of Bloomberg terminal revenue would represent ~$60M in ARR.

---

## 4. Product & Technology

**Core Capabilities**

1. **AI-Generated Company Analysis:** For any publicly traded company, Dataglade generates clear, structured analyses covering financials, business model, competitive positioning, and risk factors. Critically, every number cited is backed by a citation to Dataglade's proprietary financial data warehouse -- not a hallucination, not a third-party summary.

2. **AI-Generated Financial Models:** The platform auto-builds financial models (income statement, balance sheet, cash flow, key ratios) for any public company, updated from SEC filings and financial data feeds.

3. **Proprietary Financial Data Warehouse:** The foundational moat. Dataglade has built or licensed and structured a financial data warehouse covering public company filings. The AI layer generates analysis from this proprietary data -- meaning outputs are auditable, citation-backed, and accurate in a way that general-purpose LLMs operating on internet-scraped data cannot be.

4. **Research Platform:** An integrated workspace where investors can ask questions, generate reports, compare companies, and explore financial metrics -- a Bloomberg Terminal for the AI era, at a fraction of the cost.

**Technical Moat**

The citation architecture is the key differentiator. Financial LLM products fail adoption in professional settings because investors cannot trust unverified AI outputs. Dataglade approach -- every number traceable to proprietary source data -- is the right answer to the trust problem.

---

## 5. Business Model

Dataglade likely operates on a SaaS subscription model:

1. **Per-Seat Terminal Subscription:** Professional investors subscribe for access to the full research and data platform. Pricing could range from $500-2,000/month per seat (vs. Bloomberg at $2,000/month), creating a significant price advantage while maintaining professional-grade quality.

2. **API Access for Fintechs:** Fintech companies building investment products can access Dataglade financial data and AI analysis via API, paying on a usage or tiered subscription basis.

3. **Enterprise/Institutional Plans:** Hedge funds and wealth management firms pay enterprise contracts covering multiple seats with enhanced data access.

4. **Potential Data Licensing:** The proprietary financial data warehouse itself has licensing value to institutional buyers beyond the consumer interface.

---

## 6. Traction & Milestones

- $1B+ in daily trades informed -- a significant claim that implies meaningful adoption among institutional investors
- Team of 2 with YC W23 vintage -- approximately 3 years post-YC, still at 2 people
- Active social presence (Twitter, LinkedIn, Facebook) -- suggests consumer/prosumer positioning alongside institutional
- YC Group Partner Jared Friedman -- one of YC most experienced partners, particularly in technical companies
- No publicly disclosed funding beyond YC

Key unknowns: Current ARR, number of paying customers, breakdown between hedge funds vs. RIAs vs. fintechs, and the quality/coverage of the financial data warehouse.

---

## 7. Competitive Landscape

| Competitor | Price Point | AI Capability | Proprietary Data | Gap vs. Dataglade |
|---|---|---|---|---|
| Bloomberg Terminal | $24K/seat/year | Limited | Yes | Expensive, not AI-native, raw data |
| FactSet | $12-20K/seat/year | Growing | Yes | Legacy UX, high cost |
| Refinitiv / LSEG | $10-15K/seat/year | Limited | Yes | Similar to FactSet |
| Morningstar | $3-5K/seat/year | Moderate | Partial | Retail-focused, limited depth |
| Tegus / AlphaSense | $12-20K/seat/year | Good (search) | Partial | Expert networks, not financial models |
| Perplexity Finance | Emerging | High | No | No proprietary data warehouse; hallucination risk |
| Kensho (S&P) | Enterprise | Yes | S&P Data | Embedded in S&P ecosystem, not standalone |

Dataglade positions against the Bloomberg/FactSet oligopoly on price and AI-native UX, while differentiating from AI-only competitors through proprietary data and citation reliability.

---

## 8. Team

**Ash Rai -- Co-Founder & CEO**

Ash origin story is genuinely remarkable: he founded a hedge fund from his freshman dorm room at Vanderbilt, scaled it to $1M AUM before turning 20, became the country's youngest registered investment advisor, and built Dataglade because he was cut off from his university Bloomberg Terminal for overuse. This is the canonical founder-market fit story: the product is built by the exact user who needed it and could not find it. He graduated early from Vanderbilt with degrees in Economics, History, and Classics.

**Patrick Higgins -- Co-Founder**

Patrick background is in tinkering with computers and building apps from an early age, with stock trading experience. Technical co-founder profile. Limited public information beyond the YC bio.

---

## 9. Risks & Mitigations

| Risk | Severity | Mitigation |
|---|---|---|
| Financial data accuracy and hallucination | High | Citation architecture + proprietary warehouse is the mitigation; any accuracy failure damages trust irreparably in this market |
| Bloomberg/FactSet building competitive AI products | High | Large incumbents are investing heavily; Dataglade must establish institutional relationships and brand trust before incumbents close the gap |
| Data warehouse coverage gaps | Medium | Public company SEC filing coverage is tractable; the challenge is timeliness and exotic data types |
| 2-person team building production financial infrastructure | High | Most critical risk; financial data systems require reliability at 99.9%+ uptime during market hours |
| Regulatory risk for investment advice implications | Medium | Platform is data/research, not regulated investment advice; clear disclaimers required |
| No disclosed external funding | Medium | Revenue must be supporting operations; question is whether growth is constrained by capital |
| Competition from Perplexity, OpenAI entering finance | Medium | General LLMs without proprietary data still have accuracy problems in finance |

---

## 10. Investment Thesis

**Bull Case:** Dataglade has exceptional founder-market fit, a real technical moat (proprietary data warehouse with citation-backed AI), and validated institutional adoption ($1B+ daily trade influence). The Bloomberg Terminal is the most hated necessary evil in finance -- the majority of Bloomberg users would switch to something better and cheaper if they trusted it. Dataglade has the right architecture (citations + proprietary data) to earn that trust. A Series A with focused commercial investment could drive rapid enterprise expansion in a market with 5-figure ACV contracts.

**Bear Case:** Financial data infrastructure is notoriously expensive to build, maintain, and keep accurate at institutional quality. At 2 people and 3 years post-YC, the team has not yet scaled -- suggesting either the product is not converting institutional users to paid, or growth has been constrained by team/capital.

---

## 11. Verdict

**Preliminary Rating: High Interest -- Founder-Market Fit is Exceptional**

Ash Rai background as the country's youngest registered investment advisor who literally built Dataglade because he could not afford Bloomberg is one of the most compelling founder-market fit stories in this cohort. The product addresses a real, multi-billion dollar problem with a technically sound approach. The primary diligence focus must be on (a) ARR and paying customer count, (b) data warehouse coverage and accuracy validation, and (c) whether the 2-person team can scale the necessary infrastructure. If ARR is $500K+ and growing, this is a strong Series A opportunity with a potential path to disrupt one of the most profitable B2B subscription businesses in the world.

---

## 10 Questions for the Founders

1. What is Dataglade current ARR, number of paying customers, and breakdown between individual investor seats, hedge fund/institutional subscriptions, and fintech API customers?

2. The $1B+ in daily trades informed is a compelling claim -- how do you measure and attribute that figure, and can you share the profile of the institutional investors generating that trade volume?

3. How is the proprietary financial data warehouse built -- are you sourcing directly from SEC EDGAR and cleaning/structuring the filings yourselves, licensing from a data provider like Calcbench or XBRL US, or a combination?

4. When an AI-generated analysis is wrong -- and financial AI will occasionally produce errors -- what is the product experience, how do you detect it, and how do you prevent it from damaging customer trust?

5. How does Dataglade per-seat pricing compare to Bloomberg, and what is the primary objection you hear from prospects who do not convert -- is it trust, coverage, features, or procurement complexity?

6. Jared Friedman at YC backed this -- what has been the most valuable thing YC brought you beyond capital, and which specific YC introductions have driven the most customer traction?

7. Ash, you ran an actual hedge fund before building this. What does your personal investment research workflow look like today -- do you use Dataglade exclusively, or are there still tasks you do manually that the product cannot yet handle?

8. What is your data pipeline for keeping financial models current -- how quickly are filings processed when an earnings report drops, and what is the SLA for model refresh during earnings season?

9. How are you thinking about international expansion beyond US public equities, and what would be required (data infrastructure, regulatory) to cover LSE, TSX, or APAC markets?

10. At 2 people and 3 years post-YC, what has constrained growth -- have you been focused on product depth, deliberately staying small, or is there a go-to-market challenge you have not yet solved?