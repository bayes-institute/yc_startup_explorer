# Investment Memo: Respan (YC W24)

**Company:** Respan (formerly Keywords AI)
**Website:** https://respan.ai
**Batch:** W24 (Winter 2024)
**Stage:** Seed ($5M raised, March 2026)
**Team Size:** 15
**Location:** San Francisco, CA
**Founders:** Hanhe (Andy) Li (CEO), Raymond Huang (CTO), Hendrix Liu (Head of Sales)
**Industries:** AIOps, Artificial Intelligence, Developer Tools, SaaS, Monitoring
**Investors:** Gradient Ventures, Y Combinator, Hat-Trick Capital, XiaoXiao Fund, Antigravity; notable angels including CTOs of Retell AI and Mem0

---

## 1. Industry Reality and Underlying Pain

AI applications running in production fail in ways that are invisible to standard monitoring infrastructure. An LLM-powered customer support agent might silently degrade in accuracy as the underlying model version is updated, spend 10x more than budgeted when a new user behavior pattern triggers token-heavy responses, or fail to invoke the correct tool on 0.3% of calls -- a rate that compounds into thousands of failed transactions per day at scale.

Traditional software observability tools (Datadog, Grafana, Prometheus) can monitor latency, error rates, and throughput -- binary measures of whether software is running. They have no concept of whether an LLM output is correct, relevant, or safe. Evaluating AI output quality requires measuring against subjective criteria that change with context: "is this customer support response accurate?" is a fundamentally different question than "did this API endpoint return a 200?"

The pain is particularly acute for multi-step agent workflows, which have become the dominant AI application pattern in 2025-2026. When an agent makes 15 sequential LLM calls, uses 4 tools, and retrieves from 2 knowledge bases before producing an answer, a failure in step 7 propagates silently to the final output. Debugging requires reconstructing the entire chain from raw logs -- a task that takes hours per incident and requires deep expertise.

---

## 2. Why This Problem Deserves a Company Now

**The production AI inflection point has arrived.** In 2023, most AI applications were single-call completions. In 2025-2026, companies across every sector are deploying multi-step AI agents in customer-facing workflows. Retell AI runs 1M+ hourly LLM calls. Mem0 powers memory layers for AI applications at scale. The volume and complexity of production AI has crossed the threshold where informal monitoring is inadequate.

**Quality failures in AI have real commercial consequences.** A wrong LLM output in a customer support agent damages customer relationships. A hallucinated drug interaction in a healthcare AI creates liability. An incorrect financial calculation in an AI analyst tool creates regulatory exposure. As AI moves from demo to mission-critical, the demand for rigorous quality monitoring scales with the stakes.

**The LLM provider landscape has fragmented.** With 1,000+ available models across OpenAI, Anthropic, Google, Meta, Mistral, and dozens of open-source options, teams need a routing layer that abstracts provider-specific APIs, handles fallbacks when a provider goes down, enforces spend limits, and caches responses.

**The observability category is being created now.** The companies that establish standard developer workflows during this formative period will have durable advantages from integration depth, developer habit formation, and accumulated benchmark data.

---

## 3. What Customers Did Before

**Custom logging pipelines.** Teams built internal dashboards in Datadog or custom Postgres + Grafana stacks. These captured raw inputs and outputs but provided no quality evaluation capability and required significant engineering investment.

**Pre-deploy notebook evals.** Teams ran manual evaluation scripts on test sets before shipping new prompt versions -- a practice that only tests anticipated scenarios, runs only at deploy time rather than continuously in production, and has no mechanism for detecting when production distribution drifts from the test set.

**Single-model, single-provider hardcoding.** Teams picked OpenAI GPT-4 and hardcoded it everywhere. When OpenAI had an outage or updated the model behavior, the application broke.

**User complaints as the QA signal.** The most common way teams discovered quality regressions was when a user complained or when a social media post went viral -- meaning problems ran in production for days or weeks before detection.

---

## 4. Product Mechanics

Respan provides a unified control plane for AI engineering teams built around three integrated components:

**AI Gateway.** A single API endpoint that routes LLM traffic to 1,000+ models from all major providers. Features include: automatic failover when a provider has an outage, response caching to reduce cost and latency for repeated queries, spend limits per team or per user, and a unified SDK that eliminates provider-specific client code.

**Observability and Tracing.** Every LLM call, tool invocation, retrieval operation, and agent turn becomes a "span" in a unified trace. Developers see exactly what their agent did -- inputs, outputs, latency, token counts, and cost -- at each step of a multi-step workflow. Alerting triggers when cost, latency, error rate, or token usage crosses configured thresholds. The platform has processed 80 trillion+ tokens and handles 1B+ logs and 2T+ tokens per month.

**Evals.** Automated evaluation of LLM outputs against developer-defined criteria. Evals run both on test sets before deploy (pre-production regression testing) and continuously against production traffic samples (ongoing quality monitoring). Supported evaluation methods include: rule-based scoring, LLM-as-judge scoring, and human-in-the-loop review workflows.

**Ecosystem integration.** Works with all major AI frameworks (LangChain, LlamaIndex, CrewAI, AutoGen) and is SOC2 and HIPAA compliant for enterprise and healthcare deployments.

**Customer evidence:** Retell AI runs 1M+ hourly LLM calls on Respan. Mem0 built a 99.99% reliable memory layer using Respan's observability. Octolane AI cut LLM debugging time by 90%. Apten deploys and debugs LLM models 10x faster.

---

## 5. Key Wedge and Differentiation

Respan's initial wedge was the **LLM gateway** -- near-universal developer need, zero switching cost to try, immediate value from day one. This created a large top-of-funnel and a data asset: Respan sees token-level usage patterns across hundreds of teams, informing product decisions and benchmarking.

As customers grew with the platform, they needed the observability and evals layers that Respan added. This natural product expansion path creates upsell revenue and deepens switching costs.

Key differentiators from point solutions:
- **Helicone** (observability only, acquired by Mintlify, now in strategic transition)
- **Langfuse** (observability and evals, open-source, no gateway routing; strong with self-hosters)
- **Braintrust** (strong evals, weaker on observability and gateway)
- **LangSmith** (LangChain-native observability; less effective for non-LangChain stacks)

Respan's integrated platform -- gateway + observability + evals -- covers more of the AI engineering workflow than any single competitor. The rebrand from "Keywords AI" to "Respan" deliberately positions the company as the AI reliability platform spanning the full agent workflow.

---

## 6. Customer Profile

**Segment 1: AI-native startups.** Companies building production AI applications that need infrastructure-level reliability from day one. Typically 5-50 person companies spending $10K-$200K/month on LLM API costs. The buyer is the founding engineer or CTO. Retell AI and Mem0 are representative. The YC alumni network is a powerful distribution channel.

**Segment 2: Enterprise AI teams.** Product and engineering teams at non-AI companies deploying AI into workflows -- healthcare documentation, financial analysis, customer support automation. These buyers are Principal Engineers or AI Platform Leads. Enterprise compliance credentials (SOC2, HIPAA) are table stakes.

**Not a target:** Research teams running offline ML training pipelines, companies building with only on-premise open-source models.

---

## 7. Business Model and Pricing

**Freemium SaaS** with three tiers (Free, Team, Enterprise).

- **Free tier:** Generous limits for individual developers and early-stage teams. Designed for adoption and usage data accumulation.
- **Team tier:** Likely usage-based (per-token processed, per-log stored, or per-eval run) with a monthly minimum.
- **Enterprise tier:** Annual contracts with custom pricing, dedicated support, SSO, on-prem options, and enhanced compliance features.

The usage-based component creates a natural land-and-expand motion: as customers' AI applications grow in volume, their Respan spend grows proportionally.

**Gateway margin risk.** If Respan resells LLM API capacity at or near cost, gateway revenue may be near zero-margin. The revenue strategy should be concentrated in the observability and evals subscription.

---

## 8. Competitive Landscape

| Competitor | Funding | Model | Key Gap vs. Respan |
|---|---|---|---|
| Langfuse | ~$4M | Open-source; observability + evals | No managed gateway routing; self-hosted complexity; no enterprise sales motion |
| Helicone | Undisclosed | Observability; acquired by Mintlify | Product focus shifting |
| Braintrust | ~$15M | Evals-first | Weaker on observability tracing and gateway features |
| LangSmith | Part of LangChain | Observability + evals | LangChain-coupled; less effective for non-LangChain stacks |
| Arize | $38M Series B | ML monitoring (broader) | Less LLM-native; enterprise-focused traditional ML monitoring |
| Datadog | Public ($30B+ market cap) | Enterprise observability | Adding LLM monitoring features; dominant in enterprise but not developer-native |

The competitive landscape is fragmented and consolidating. Helicone's acquisition by Mintlify removes one direct competitor. Langfuse's open-source model creates a "build vs. buy" alternative. Datadog is the long-term enterprise threat -- it has the distribution and enterprise relationships to bundle LLM observability into existing contracts.

---

## 9. Expansion Path

**Near-term (0-18 months):**
- Expand enterprise sales motion -- SOC2 and HIPAA certifications already in place; need enterprise AE hires
- Deepen evals -- LLM-as-judge scoring, human review queues, regression tracking across prompt versions
- Expand internationally as EU AI Act compliance requirements create demand for auditability of AI systems

**Medium-term (1-3 years):**
- "Self-driving observability" -- move from passive monitoring to proactive issue detection and automated remediation
- Proactive model recommendations -- given visibility into latency, cost, and quality across 1,000+ models, recommend optimal model routing for each use case

**Long-term:**
- AI reliability platform for regulated industries -- healthcare, financial services, legal
- Benchmark data product -- aggregated, anonymized benchmarks across the 1,000+ models the gateway touches

---

## 10. What Is Missing from Public Data

**Revenue and ARR are not disclosed.** The $5M seed round (March 2026) provides a data point, but understanding ARR, growth rate, and the mix between startup and enterprise customers is critical.

**Gateway economics.** If Respan passes through LLM API costs at near-zero margin, the 80T+ token volume does not translate into meaningful revenue from the gateway itself. The business case rests on conversion of gateway users to paid observability and evals subscriptions. The conversion rate from free gateway use to paid subscription is the most important metric not in the public record.

**Paid customer count vs. total users.** "100+ AI startups and enterprise teams" is the stated customer count. The split between free and paid is unknown.

**Langfuse open-source threat.** Langfuse can be self-hosted for free. Understanding how often Respan loses deals to self-hosted Langfuse is critical.

**Team scaling plans.** At $5M raised, with significant infrastructure costs (hosting 1B+ logs and 2T+ tokens per month), the burn rate and runway are important context for understanding whether the company has time to convert its developer footprint into enterprise revenue.

---

## 11. Founder Interview Questions

1. What is your current ARR, and what percentage comes from startup customers (Team tier) versus enterprise contracts? What is the ARR growth rate over the last 12 months?

2. You process 80 trillion+ tokens through the gateway -- what is your blended gross margin on gateway traffic after passing through LLM provider API costs? Is the gateway itself profitable, or is it purely a customer acquisition mechanism?

3. Langfuse is open-source and self-hostable at zero marginal cost. How often do you encounter teams that choose self-hosted Langfuse over Respan, and what is the primary argument for choosing Respan in deals where you win?

4. When you rebranded from Keywords AI to Respan in February 2026, you shifted the narrative from "routing" to "observability and evals." Has that shift changed who is initiating contact with you, what they are willing to pay, and how long the sales cycle is?

5. Retell AI runs 1M+ hourly LLM calls on Respan -- at what level of volume does a customer of that scale have economic incentive to build internal infrastructure rather than continuing to pay a third party?

6. What is your Net Revenue Retention (NRR) among paying customers today?

7. The tagline "self-driving observability" implies automated remediation is the vision. When does that ship, and what does it look like -- automated prompt rollback, automated model switching, or something else?

8. Datadog announced LLM monitoring features. At what enterprise deal size does Datadog become a competitive option for your target customers, and do you currently see them in competitive evaluations?

9. Several of your investors are also active users (CTO of Retell AI, CTO of Mem0) -- what percentage of your current paid customer pipeline has come through angel investor warm introductions versus organic inbound from the developer community?

10. You have 15 people and recently raised $5M. What is your current monthly burn, and how many months of runway does the $5M provide? What ARR milestone triggers your next round?
