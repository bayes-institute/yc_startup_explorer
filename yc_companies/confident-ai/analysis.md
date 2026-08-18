# Investment Memo: Confident AI

**Date:** August 2026  
**Batch:** YC W25  
**Stage:** Seed  
**Sector:** Developer Tools / Generative AI / Open Source / B2B SaaS  
**Location:** San Francisco, CA  
**Team Size:** 7  
**Website:** confident-ai.com

---

## 1. Executive Summary

Confident AI provides enterprises with an all-in-one platform to evaluate, observe, red team, and govern AI applications. Built by the creators of DeepEval, an open-source LLM evaluation framework with 16,000+ GitHub stars and 8 million monthly downloads, Confident AI translates battle-tested open-source evaluation algorithms into enterprise infrastructure. The platform spans four products: LLM Evaluation, LLM Observability, AI Red Teaming, and AI Governance. Customers include Panasonic, Toshiba, Samsung, Phreesia, Syngenta Group, Epic Games, Humach, and Finom. Pricing ranges from free to USD 200/month (Starter), USD 2,000/month (Team), and custom Enterprise contracts.

**Recommendation: Strong Buy.** Confident AI has the ideal foundation for an AI infrastructure company: open-source product with viral adoption (16k stars, 8M downloads), a clear enterprise monetisation path, a differentiated technical moat (50+ research-backed eval metrics), and name-brand enterprise customers already on the paid tier. The AI quality and safety platform category is emerging rapidly and Confident AI is well-positioned to lead it.

---

## 2. Company Overview

Confident AI was founded in 2024 by Jeffrey Ip (CEO, former Google and Microsoft SWE) and Kritin Vongthongsri (Co-Founder, AI researcher, CHI-published author, former Princeton ORFE and CS student). Jeffrey created DeepEval, the open-source LLM evaluation framework, and grew it to over 400,000 monthly downloads (now 8 million according to the company description) before starting Confident AI to build the enterprise infrastructure layer on top.

The product strategy is a classic open-core playbook: DeepEval (open-source) drives developer adoption and brand recognition, while Confident AI (commercial platform) monetises enterprise teams that need collaboration, governance, observability, and security features beyond what the open-source library provides. This is the same model that made Datadog, HashiCorp, and Elastic successful.

---

## 3. Problem and Market Opportunity

**The Problem**

As enterprises deploy LLM-powered applications into production, they face a critical and underserved challenge: how do you know if your AI is working correctly? Traditional software has deterministic outputs that can be tested with unit tests. LLMs produce probabilistic outputs that change with every call, hallucinate facts, drift in quality over time, and can be manipulated by adversarial inputs. The standard engineering quality assurance toolchain does not apply.

This creates three distinct problems. First, pre-deployment: teams cannot systematically evaluate whether a new model, prompt, or pipeline change improves or regresses quality. Second, production: teams cannot observe whether live AI quality is degrading without manually sampling outputs. Third, security and compliance: regulated industries cannot demonstrate that AI systems meet safety and governance standards required by law or internal policy.

**Market Sizing**

The LLM operations (LLMOps) and AI quality platform market is nascent but growing explosively alongside AI adoption. Datadog's observability business is valued at approximately USD 20 billion. The AI observability market is projected to reach USD 5 to 10 billion by 2028. The AI governance and compliance market, driven by the EU AI Act and emerging global AI regulation, adds additional addressable market. Confident AI's combined TAM (eval + observability + red teaming + governance) is conservatively USD 5 billion, potentially USD 20+ billion as AI adoption scales.

**The Why Now**

Enterprise AI deployment has crossed an inflection point. Companies that were experimenting with LLMs in 2023 are now running them in production. The gap between experimentation and production-grade quality assurance is becoming painfully obvious. Simultaneously, the EU AI Act and emerging global AI regulation are creating compliance mandates that require documented evaluation, monitoring, and governance processes. Confident AI addresses both the operational and regulatory drivers.

---

## 4. Product and Technology

**LLM Evaluation**

Postman for AI evaluation. Operators connect any AI app via API endpoint (no SDK rewrite required), define a golden dataset and eval metrics, and run experiments across the whole app, not just individual prompts. Key features: multi-turn conversation testing; side-by-side experiments (change a model, prompt, or pipeline step and compare results); automated evals on every PR via CI/CD integration (GitHub Actions for evals); 50+ research-backed eval metrics powered by DeepEval including hallucination, faithfulness, tone, safety, and task completion; alignment metrics comparing automated scores to human annotations.

**LLM Observability**

Eval-first observability, not just another APM (Application Performance Monitor). Features: two-line SDK integration or OpenTelemetry; online evaluations on 100% of traces (no sampling); configurable thresholds with real-time alerts to Slack, PagerDuty, and email; automatic dataset curation from production traces; agent graph visualisation for complex multi-step workflows; user-level analytics; model cost and latency tracking. Pricing: USD 1/GB trace storage, claimed 3x cheaper than alternatives, with customer-controlled retention periods.

**AI Red Teaming**

Automated adversarial testing against OWASP Top 10 for Agentic Applications 2026, NIST AI RMF, and custom policies. Thousands of adversarial probes scored by CVSS severity with exact prompt, output, and remediation guidance. Continuous red teaming across every AI app in a portfolio with risk concentration tracking over time.

**AI Governance**

Organisation-wide enforcement of AI quality standards. Define controls (operational, runtime, pre-deployment), bundle into policies by environment (staging vs. production), enforce automatically on a schedule, and generate compliance reports with project owners. Prevents the compliance scramble before regulatory audits.

**Technical Moat**

The moat has two components. First, the DeepEval open-source library with 50+ research-backed metrics is the community standard for LLM evaluation; switching to a competitor means losing access to those metrics and the community ecosystem. Second, the enterprise data flywheel: as teams run evaluations and build datasets in Confident AI, that institutional knowledge (golden datasets, custom metrics, eval history) is not easily portable. The MCP-native workflow integration (Cursor, Claude Code, MCP-compatible editors) is also a meaningful adoption driver for developer teams.

---

## 5. Business Model and Revenue

Confident AI uses a freemium, product-led growth model with clear tier escalation:

- **Free (Forever):** Full LLM unit and regression testing, evals in CI/CD, LLM tracing, prompt versioning. Limited to 2 seats, 1 project, 5 test runs/week, 1 GB-month traces.
- **Starter (USD 200/month):** No-code eval workflows, custom metrics, online evals on live traffic, annotation queues, chat simulations, alerting, full API. Up to 5 projects, 5 GB-months traces, then USD 1/GB.
- **Team (USD 2,000/month):** Metric and dataset versioning, git-based prompt workflows, custom RBAC, SOC2, SSO, dedicated support. Unlimited projects, 75 GB-months traces, then USD 1/GB.
- **Enterprise (custom):** On-prem deployment, custom data residency, HIPAA, 24/7 support, AI red teaming and governance modules.

This pricing structure is well-designed: the free tier drives developer adoption; Starter captures solo developers and small teams; Team captures team-level enterprise buyers; Enterprise captures regulated industries with compliance requirements. The USD 1/GB trace pricing is positioned as 3x cheaper than alternatives, a clear acquisition message.

---

## 6. Traction and Metrics

**What is Known**
- DeepEval open-source: 16,000+ GitHub stars, 8 million monthly downloads (used by teams at OpenAI, Google, and Microsoft per product page)
- Enterprise customers: Panasonic, Toshiba, Samsung, Phreesia, Syngenta Group, Epic Games, Humach, Finom
- 7-person team (small, capital-efficient)
- 4 active job postings
- W25 batch (very early stage with strong pre-existing traction from open-source)

**What is Unknown**
- ARR and paid customer count
- Conversion rate from free/OSS users to paid plans
- Enterprise contract sizes and NRR
- Churn rate

**Open-Source Signal:** 16k GitHub stars and 8M monthly downloads is exceptional for an 18-month-old evaluation framework. For context, this puts DeepEval in the top tier of LLMOps open-source projects globally. The organic enterprise customer list (Panasonic, Samsung, Epic Games) without disclosed paid marketing spend suggests strong product-led growth.

---

## 7. Team Assessment

**Jeffrey Ip, CEO and Co-Founder:** Creator of DeepEval. Former SWE at Google and Microsoft. Princeton-educated. His ability to build a 16k-star open-source project while at these companies, then commercialise it, demonstrates both technical depth and entrepreneurial drive. He is the primary author of the DeepEval library and has deep personal credibility in the LLM evaluation community.

**Kritin Vongthongsri, Co-Founder:** AI researcher, CHI-published author (top HCI conference). Former NLP pipeline builder for a fintech startup. Princeton ORFE and CS graduate (2024). Academic rigor in AI systems combined with applied NLP experience is well-suited for a company that competes on the depth and accuracy of its evaluation metrics.

**Team Assessment:** At 7 people, the team is lean but appropriate for the stage. Jeffrey's open-source community credibility is a genuine moat: he is a known and trusted name in the LLM evaluation space, which dramatically lowers customer acquisition cost for the developer and SMB tiers. The team lacks obvious enterprise sales experience, which will matter as they move upmarket toward the Panasonic and Samsung-sized enterprise deals.

**YC Partner:** Tom Blomfield (founder of Monzo). Strong operational and fundraising expertise, though not an AI specialist.

---

## 8. Competitive Landscape

**Direct Competitors**
- **LangSmith (LangChain):** LLM observability and evaluation from the dominant LLM application framework. Strong integration within the LangChain ecosystem. Less strong as a standalone evaluation platform.
- **Weights and Biases (W&B):** ML experiment tracking that is expanding into LLM evaluation. Strong brand in ML community, less strong in enterprise LLMOps.
- **Arize AI:** LLM observability and monitoring with strong enterprise sales. More expensive than Confident AI and less eval-native.
- **Helicone / Langfuse:** Open-source LLM observability tools competing on cost and simplicity.
- **Promptfoo:** Open-source red teaming and evaluation tool.

**Confident AI's Differentiation**

1. Open-source community moat: DeepEval is the most widely adopted LLM evaluation framework; Confident AI inherits this community distribution advantage.
2. Eval-first design: unlike observability tools that added eval as an afterthought, Confident AI built evaluation as the core primitive. Everything else (observability, governance) wraps around evaluation.
3. All-in-one scope: covers eval + observability + red teaming + governance in one platform, reducing toolchain sprawl.
4. Pricing: USD 1/GB trace is genuinely 3x cheaper than Datadog and Arize for observability-only use cases.

---

## 9. Investment Thesis

**Bull Case:** Confident AI becomes the Datadog of AI quality: the default platform every enterprise uses to monitor, evaluate, and govern AI applications. The open-source community distribution (8M monthly downloads) converts to enterprise ARR as companies move AI from experimentation to production. The AI governance module becomes a compliance necessity as global AI regulation tightens. The company reaches USD 50 million ARR in 3 years on the back of strong PLG motion and enterprises paying USD 24,000+ per year (Team tier and above). IPO or acquisition at USD 1 to 3 billion enterprise value.

**Base Case:** Confident AI captures the LLM evaluation and observability market for mid-market AI-first companies and expands to USD 20 to 40 million ARR. Strategic acquisition by Datadog, Snowflake, or an AI platform player at USD 200 to 500 million.

**Bear Case:** Major cloud providers (AWS, Google Cloud, Azure) bundle LLM evaluation and monitoring into their AI platform offerings. The open-source community fragments across multiple frameworks. Enterprise buyers consolidate onto Datadog (which is aggressively expanding into AI observability). Conversion from free/OSS to paid remains low.

---

## 10. Key Risks and Mitigants

| Risk | Severity | Mitigant |
|---|---|---|
| Cloud providers bundle LLM eval/monitoring into AI platforms | High | Confident AI's 50+ research-backed metrics are deeper than cloud-native tools; community moat |
| Open-source to paid conversion rate may be low | High | Enterprise customers (Panasonic, Samsung, Epic Games) already on paid tier validates conversion |
| Competitive crowding: LangSmith, Arize, W&B all competing | Medium | Eval-first design and community distribution differentiate; pricing advantage on observability |
| Team lacks enterprise sales experience | Medium | PLG motion reduces need for sales initially; will need enterprise sales hire for upmarket expansion |
| LLM evaluation methodology evolves faster than product | Low | Open-source contributors improve metrics continuously; academic founder background keeps pace |

---

## 11. Recommendation and Verdict

**Verdict: Strong Buy**

Confident AI has the ideal foundation for an AI infrastructure company. The DeepEval open-source project with 16k stars and 8M monthly downloads is a genuinely rare asset: a developer-community moat that took 18 months to build and would take a well-funded competitor years to replicate. The enterprise customer list (Panasonic, Samsung, Toshiba, Epic Games) proves the PLG-to-enterprise motion is working. The four-product platform (eval, observability, red teaming, governance) addresses the full AI quality lifecycle, not just a single workflow.

The AI quality and safety platform category is at an early but clearly defined inflection point. Enterprises are deploying AI at scale and regulators are mandating governance. Confident AI is at the right place at the right time with the right product.

**Recommended Action:** Invest at current terms. Prioritise in the portfolio. Introduce to Datadog founders and Snowflake Ventures for strategic relationships. Identify an enterprise SaaS go-to-market advisor from the Datadog or Elastic playbook.

**Suggested Check Size:** USD 750 thousand to 1.5 million at seed extension or Series A seed terms.

---

## 10 Questions for the Founders

1. **OSS to paid conversion:** What is the conversion rate from DeepEval open-source users to Confident AI paid plans? What is the time-to-convert (months from first OSS use to paid signup)?

2. **ARR and enterprise composition:** What is your current ARR? What percentage comes from Team tier (USD 2,000/month) versus Enterprise (custom) versus Starter? How many of the named enterprise customers (Panasonic, Samsung, etc.) are on paid contracts today?

3. **Enterprise expansion:** What does the expansion motion look like inside enterprise accounts? Do teams start with eval and expand to observability and governance, or do they buy all four products upfront?

4. **Metric quality and validity:** How do you validate that your 50+ eval metrics actually correlate with real-world AI quality as judged by humans? What is your methodology for calibrating metric scores against human annotation, and what are the known failure modes?

5. **Cloud provider competition:** AWS Bedrock, Google Vertex AI, and Azure AI Studio are all adding evaluation and monitoring features. What is your strategy to stay differentiated as cloud-native tooling improves?

6. **EU AI Act compliance:** The EU AI Act creates specific obligations for AI systems. Can Confident AI's governance module generate documentation that satisfies EU AI Act Article 9 (risk management) and Article 17 (quality management) requirements? Which compliance frameworks are you targeting?

7. **Red teaming depth:** How does your OWASP-based red teaming compare to specialised security firms? Have any customers used both your red teaming and a specialised AI security audit? What was the outcome?

8. **Pricing strategy:** At USD 1/GB for tracing, you are positioned as the low-cost leader in observability. Do you plan to maintain this positioning as you scale, or will pricing increase for enterprise customers? How does the observability pricing interact with eval pricing?

9. **Go-to-market at scale:** Your current motion is product-led growth via open source. At what ARR do you plan to hire dedicated enterprise sales? What does the enterprise ACV target look like for a Team or Enterprise customer?

10. **Fundraising plans:** What is your current runway and burn rate? What are the milestones you want to hit before your Series A, and what valuation target are you working toward?
