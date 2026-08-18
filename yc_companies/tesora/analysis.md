# Tesora — Investment Memo

**Batch:** S25 (Summer 2025)
**Location:** San Francisco, CA
**Industry:** Artificial Intelligence, Insurance
**Status:** Active
**Founders:** Vivek Rao (CEO), Federico Reyes Gomez (CTO)
**Website:** https://tesora.ai
**Team Size:** 5

---

## 1. Industry Reality and Underlying Pain

The actuarial profession sits at the center of every pricing, reserving, and risk management decision in property and casualty (P&C) insurance — yet it remains one of the most analytically intensive, workflow-fragmented, and tooling-constrained professions in financial services. A typical actuarial workflow at a P&C carrier involves pulling loss data from multiple systems, applying manual adjustments for development and on-leveling, fitting statistical distributions, building rate factors, and deploying pricing into a rater — a process that can take weeks to months for a single rate filing and requires deep credentialed expertise at every step.

The structural problem is a compound of three forces. First, the actuarial talent pool is genuinely scarce: the Casualty Actuarial Society has fewer than 10,000 credentialed members in North America, and the pipeline for new credentialed actuaries takes 7 to 10 years of exams and work experience. Second, the tools actuaries use are largely unchanged from the 1990s — Excel, SAS, and proprietary legacy rater platforms — which require manual data assembly, offer no reproducibility guarantees, and generate audit trails that are difficult to defend to regulators. Third, commercial pressure on carriers has intensified: rapid loss cost inflation, catastrophe model volatility, and the growth of specialty lines have forced carriers to re-rate more frequently and more granularly, multiplying the actuarial workload without proportional headcount growth.

The result is a profession where people with the most scarce and valuable judgment — the actuaries themselves — spend the majority of their time on mechanical data assembly, model execution, and format conversion rather than on the actuarial judgment those credentials exist to exercise.

---

## 2. Why This Problem Deserves a Company Now

The convergence of three trends makes 2025 the right moment:

- **LLM capability maturity**: Large language models and code-generating agents have reached the capability threshold to reliably execute structured, repeatable analytical workflows — exactly the kind of deterministic, rule-following tasks that actuarial data assembly and model execution represent.
- **Regulatory environment shift**: State insurance regulators have begun accepting electronic rate filings with AI-assisted documentation. At the same time, SOC 2 and audit-trail requirements create a compliance moat for vendors that provide full reproducibility — which incumbents typically cannot.
- **Carrier economics pressure**: Combined ratios across P&C lines deteriorated significantly in 2022 to 2024, forcing carriers to find cost-efficiency in back-office actuarial functions without sacrificing the judgment quality that regulators and reinsurers demand.
- **On-premise AI deployment feasibility**: Enterprise-grade AI that runs on customer infrastructure has become economically viable, removing the data-sovereignty objection that previously blocked AI adoption in heavily regulated insurance environments.

---

## 3. What Customers Did Before

Before Tesora, actuarial teams at P&C carriers, reinsurers, and MGAs relied on:

- **Excel and SAS**: The dominant actuarial toolchain for decades. Excel for development triangles, on-leveling factors, and rate indication work; SAS for statistical modeling. Both require manual data extraction from source systems, manual formula maintenance, and produce outputs that are difficult to reproduce or audit.
- **Proprietary rater platforms**: Homegrown or vendor-built rating engines (Duck Creek, Majesco, Guidewire) that store rate tables but offer no AI assistance with setting the rates themselves.
- **Actuarial consulting firms**: Milliman, Willis Towers Watson, and smaller boutiques are hired for large rate filings or reserve certifications — at $200 to $500 per hour for credentialed actuarial time. Extremely expensive and creates scheduling dependencies.
- **Manual handoff processes**: Data extraction from core systems into actuarial tools required manual exports, transformation scripts, and QA checks — time-consuming, error-prone, and not documented in a way that regulators could easily inspect.

The defining characteristic of the status quo is that actuarial judgment and mechanical execution were inseparable — the actuary had to do both because no tool existed to separate them.

---

## 4. Product Mechanics

Tesora builds AI agents that handle the mechanical workflow around actuarial analysis while keeping the actuary in the seat for every decision. The product operates in two primary domains:

**Insight agents** (loss modeling, on-leveling, market research):
- Automatically pull and assemble loss data from carrier systems
- Apply actuarial development methods (chain-ladder, Bornhuetter-Ferguson, Cape Cod) and on-leveling adjustments
- Generate market research summaries and benchmark analyses
- Produce fully reproducible outputs with audit trails behind every calculation

**Rating agents** (base rates, factors, ILFs, callable pricing API):
- Automate construction of indicated base rates and rating factors from modeled loss data
- Build indicated loss development factors and class relativities
- Deploy a callable pricing API that integrates with the carrier rater so rate changes flow automatically from actuarial to pricing

Tesora deploys inside the customer existing infrastructure — on their servers, under their IT control — with no shared servers and no data leaving the customer environment. This is a deliberate architecture choice driven by regulatory requirements and insurance data sensitivity. The company is SOC 2 Type II certified, reflecting a serious compliance posture that matches carrier procurement requirements.

---

## 5. Key Wedge and Differentiation

Tesora most defensible characteristics:

- **Insurance-domain specificity**: The agents are trained and tuned on actuarial methods, not generic analytical tasks. An LLM-powered spreadsheet tool could assist, but it would not know the difference between a chain-ladder and a Bornhuetter-Ferguson method or understand when to apply which. Domain-specific fine-tuning creates a knowledge gap that takes years to close.
- **On-premise deployment**: The no-shared-servers architecture is a structural requirement for carrier adoption. This immediately disqualifies most AI-as-a-service competitors and creates a differentiated sales position.
- **Full audit trail**: Regulators and internal audit functions require that every actuarial output be traceable to its inputs and methods. Tesora reproducibility guarantee is a direct response to the single largest actuarial compliance requirement.
- **Founder profile**: The CEO brings McKinsey and Sycamore Partners background — credibility in C-suite insurance conversations and understanding of how carriers make capital allocation decisions. The CTO brings Stanford CS plus Google Document AI and graph neural network research (Kumo) — the technical profile needed for structured document understanding in actuarial workflows.
- **Forward-deployed partnership model**: The company explicitly commits to staying hands-on until the work is live and holding up in production — a success-driven implementation model that builds customer trust and reduces churn risk.

---

## 6. Customer Profile

Primary customer segments:

1. **P&C insurance carriers (regional and mid-market)**: Companies with $100M to $5B in written premium that have actuarial teams of 3 to 20 people and are actively filing rate changes in multiple states. Large enough to have actuarial volume justifying the platform but not large enough to have built proprietary automation internally.
2. **Reinsurers**: Reinsurance actuarial teams that perform treaty pricing, portfolio analytics, and reserve reviews — with similar workflow pain but often even smaller teams relative to their data complexity.
3. **Managing General Agents (MGAs)**: Fast-growing specialty insurers that often lack deep in-house actuarial resources but are required by carrier partners and regulators to demonstrate actuarial rigor. This segment has the highest growth rate and greatest unmet need.

The ideal champion is a Chief Actuary or VP of Actuarial who is frustrated with Excel limitations and looking for a way to demonstrate ROI on actuarial process improvement to a CFO or CTO.

---

## 7. Business Model and Pricing

No specific pricing is publicly disclosed. Likely structure:

- **Annual software license**: Tied to actuarial module scope (insight only vs. insight plus rating) and number of lines of business covered — estimated $100K to $500K ARR per carrier depending on complexity.
- **Professional services at implementation**: The forward-deployed model implies meaningful upfront fees to configure data integrations, validate methods with the customer actuaries, and achieve live production status.
- **Usage or outcome-based component**: Possible future evolution toward pricing tied to rate filings processed or basis points of loss ratio improvement, aligning Tesora economics with carrier outcomes.

The B2B enterprise model with deep workflow integration implies high switching costs and strong net revenue retention once live.

---

## 8. Competitive Landscape

- **Guidewire / Duck Creek / Majesco**: Core insurance platform vendors that own the rater and policy admin layer. They could theoretically add actuarial AI, but development cycles are slow and their focus is on policy administration rather than actuarial analytics.
- **Willis Towers Watson / Milliman**: Actuarial consulting firms and legacy software vendors (ResQ, RADAR). Software products are not AI-native, and consulting firms have no incentive to automate their billable actuarial hours.
- **Verisk / ISO**: Data and analytics vendors that provide industry loss development factors and exposure data. They are data providers, not workflow automation companies.
- **General AI coding tools (Copilot, Cursor)**: Could assist actuaries in writing SAS or R scripts but have no actuarial domain knowledge, no insurance data integration, and no regulatory audit trail.
- **Gradient AI / Planck / Hims**: AI companies in the insurance vertical focused on underwriting automation and fraud detection rather than actuarial reserving and rating.

The honest competitive risk is a well-funded vertical AI company entering actuarial specifically, or a large carrier building internal tooling. Both risks require 18+ months to execute at Tesora current level of domain depth.

---

## 9. Expansion Path

- **Phase 1 — Wedge**: Win 5 to 10 P&C carriers in a single line of business (likely commercial auto or workers compensation, which have large and stable actuarial datasets), proving reproducibility and regulator-defensible outputs.
- **Phase 2 — Line of business expansion**: Extend the product to additional lines within each existing customer — each new line is a meaningful expansion revenue opportunity with lower acquisition cost since the customer relationship and data integration are already established.
- **Phase 3 — Rating API**: The callable pricing API is potentially the most scalable component. If Tesora rater integrates with Duck Creek or Guidewire, the actuarial-to-rater workflow becomes a network node in the carrier core tech stack, significantly increasing switching costs.
- **Phase 4 — Reinsurer and MGA markets**: These segments have similar workflow pain but different buying processes and data structures. Each represents a distinct go-to-market motion with significant TAM.
- **Long-term**: A full actuarial operating system encompassing reserving, rating, capital modeling, and regulatory reporting — positioning Tesora as the actuarial layer of the insurance cloud stack.

---

## 10. What Is Missing from Public Data

- **Customer names and ARR**: No public disclosure of reference customers, making it impossible to assess market traction or validate the production claim.
- **Regulatory acceptance**: Whether any state department of insurance has accepted a Tesora-generated rate filing as part of an official regulatory submission is a critical validation milestone not publicly confirmed.
- **Actuary-in-the-loop workflow specifics**: How exactly the agent hands off to human review, what the error rate of automated steps is, and how the system handles ambiguous actuarial judgment calls are all unclear from public materials.
- **Depth of data integration**: Which source systems the agents can connect to out of the box versus requiring custom integration work — a critical implementation complexity factor for carrier procurement decisions.
- **Fundraising details**: Total capital raised, valuation, and investor composition beyond YC are not disclosed.
- **Actuarial hiring strategy**: With only 5 people and a highly domain-specific product, how Tesora plans to hire qualified actuarial experts who are scarce and well-compensated elsewhere is an open question.

---

## 11. Founder Interview Questions

1. Which specific actuarial workflows are fully automated today, and which still require meaningful human intervention — and what is the accuracy or error rate for the automated steps?

2. Can you name a carrier where Tesora output has been submitted to a state department of insurance as part of an official rate filing, and what was the regulatory response?

3. How do you handle a case where the AI agent produces a rate indication that the credentialed actuary disagrees with — what is the override and documentation workflow?

4. What does a typical implementation look like — how long from contract to production, how many hours of customer actuarial time are required, and what is the primary implementation risk?

5. How many carriers are in production today, what is your average ARR per customer, and what is your net revenue retention over the cohorts you have data for?

6. The actuarial talent pool is tiny and highly credentialed — how are you hiring actuarial domain experts for the team, and how many do you currently have?

7. Who in the carrier organization signs the Tesora contract — the Chief Actuary, the CTO, or the CFO — and what does the approval process typically look like?

8. What is your competitive win rate against carriers that have evaluated general-purpose AI tools (Copilot, GPT-4) for actuarial workflows, and what objections do you hear most often?

9. How does the on-premise deployment model affect your sales cycle length and cost of customer success relative to a cloud-hosted alternative?

10. What is the path to a $100M ARR business — what is your estimated TAM in addressable actuarial workflow spend, and what market penetration does that revenue level require?
