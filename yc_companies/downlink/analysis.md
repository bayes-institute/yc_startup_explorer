# Investment Memo: Downlink

**Batch:** YC W24
**Stage:** Pre-seed / Seed
**Location:** San Francisco, CA
**Team Size:** 1
**Website:** https://downlink.dev/
**YC Partner:** Nicolas Dessaigne

---

## 1. Executive Summary

Downlink is an AI infrastructure middleware platform that inserts between application developers and
LLM providers, claiming up to 3x faster inference, expanded rate limits, reduced latency, and
improved model accuracy through a single API endpoint swap. The product targets production-grade AI
engineers constrained by cost, speed, and reliability. With a zero-friction integration model — one
line of code — Downlink lowers switching cost to near zero. The central thesis is that as LLM
adoption scales, a managed optimization layer between raw model APIs and production workloads
becomes a structural necessity. This is a high-conviction infrastructure bet contingent on the sole
founder scaling a one-person operation and establishing durable differentiation before hyperscalers
and well-funded proxy competitors consolidate the space.

---

## 2. Company Overview

Downlink was founded in 2024 and completed YC Winter 2024. It operates as a single-person company
from San Francisco, providing an API proxy layer that claims performance improvements across three
dimensions: latency, rate limits, and model accuracy. The product accepts standard OpenAI-compatible
API calls and routes them through Downlink optimization infrastructure. The platform also provides
automated fine-tuning, selecting and adapting models to customer use cases without requiring manual
annotation work from customers.

---

## 3. Problem Statement

LLM APIs are powerful but impractical for demanding production workloads. Engineers building at
scale face compounding friction:

- **Rate limits:** Provider throughput caps force workarounds — retry logic, queue management,
  multi-key rotation — adding significant operational complexity.
- **Latency:** Frontier model response times are often unpredictable and too slow for real-time
  user-facing features.
- **Cost:** Token costs scale nonlinearly without intelligent routing or model-selection layers.
- **Accuracy degradation:** General-purpose models underperform on domain-specific tasks without
  fine-tuning, which is itself an arduous, annotation-heavy process.
- **Maintenance burden:** Managing multiple providers, fallback logic, and prompt versioning
  accumulates significant technical debt over time.

Any team running a production AI application today is actively wrestling with at least two of
these constraints simultaneously.

---

## 4. Solution and Product

Replace the LLM provider base URL with Downlink endpoint and immediately gain:

- **Rate limit expansion:** Through intelligent key pooling, routing across provider accounts,
  or caching strategies.
- **Latency reduction:** Via model selection, caching, and smart request routing based on
  request characteristics and historical performance.
- **Accuracy improvement:** Through automated fine-tuning pipelines that identify the optimal
  model for a use case without customer-labeled training data.

The integration path — a single base_url change across Python, TypeScript, Go, and cURL — is a
meaningful adoption advantage. Zero-friction onboarding is a genuine competitive edge early in
any product lifecycle.

The fine-tuning automation angle is the most strategically significant differentiator. If Downlink
delivers measurable task-specific accuracy improvements without annotation effort, it addresses a
pain point that pure proxy or routing products do not.

---

## 5. Market Opportunity

The AI infrastructure and tooling market is among the fastest-growing segments in software:

- Global enterprise AI spend is projected to exceed $500B by 2028, with a growing share allocated
  to inference and optimization infrastructure.
- Every engineering team building on LLMs is a potential customer, a universe expanding rapidly
  from solo developers to large enterprises.
- LLM-specific API management is nascent but following the trajectory of broader API management
  markets that reached multi-billion dollar scale.

Total addressable market is effectively every organization spending on LLM API inference —
hundreds of thousands of teams globally as of mid-2026. The near-term ICP is the production AI
engineer who has proven LLM utility and is now hitting scaling constraints, a segment growing
quarter over quarter.

---

## 6. Business Model

The architecture implies a usage-based SaaS model: customers pay per API call or volume tier,
and Downlink captures margin between provider API costs and customer pricing. This structure
benefits from:

- **Net revenue retention:** Customers growing AI usage naturally expand Downlink spend without
  any active sales motion required.
- **Scalability:** Marginal cost per additional API call is low relative to value delivered.
- **Stickiness:** Once integrated at the base_url level, the product becomes load-bearing
  infrastructure that is painful to remove.

Key risks include margin compression from falling LLM provider pricing and commoditization if
providers build equivalent features natively.

---

## 7. Traction and Metrics

Public traction data is limited given early stage and a one-person team:

- YC W24 selection with active status as of August 2026, over two years post-batch.
- GitHub organization (Titan-Systems) indicates ongoing technical development.
- Active presence on Twitter/X and LinkedIn.
- No disclosed customers, ARR, or growth figures are publicly available.

Absence of disclosed metrics is expected at this stage but creates genuine evaluation uncertainty.
The critical unknown is whether paying customers exist and what retention looks like.

---

## 8. Competitive Landscape

| Competitor | Positioning |
|---|---|
| LiteLLM | Open-source LLM proxy with broad model support; free to self-host |
| Portkey.ai | LLM gateway with observability and fallback routing |
| Helicone | Observability and caching for LLM APIs |
| OpenRouter | Multi-model routing marketplace |
| Braintrust | Evals, proxy, and logging combined |
| Azure AI / AWS Bedrock | Enterprise managed inference from hyperscalers |

Downlink differentiates on performance guarantees (3x faster) combined with automated fine-tuning
without annotation — rather than routing and observability alone. If claims hold under scrutiny,
the differentiation is meaningful. The primary risk is that provider-native tooling eventually
replicates these capabilities, eliminating the need for a middleware layer.

---

## 9. Team Assessment

**TJ Murphy — Sole Founder**

Background in internet-scale data infrastructure suggests direct experience operating large-volume,
high-throughput distributed systems. The GitHub organization name (Titan-Systems) reflects
infrastructure-first thinking. YC partner Nicolas Dessaigne — co-founder of Algolia, a developer
tools infrastructure company — is an excellent domain mentor for building API-first businesses.

Primary concern: a solo technical founder limits simultaneous progress across sales, customer
success, product iteration, and operations. The path from one to ten employees will be
determinative of whether Downlink can compete with better-staffed alternatives.

---

## 10. Investment Thesis

**Bull case:**

1. **Timing advantage:** The AI middleware layer is in its formative period. Early customer
   relationships with a frictionless working product can create durable lock-in before market
   consolidation around two or three dominant players.
2. **Developer-led distribution:** Drop-in OpenAI API compatibility enables organic spread across
   the massive installed base of teams already using OpenAI SDKs — zero custom integration
   required.
3. **Fine-tuning automation as differentiation:** If the automated model selection and fine-tuning
   pipeline delivers measurable accuracy improvements, Downlink offers a value proposition that
   pure proxy products cannot replicate cheaply or quickly.

**Bear case:** Well-funded entrants and provider tailwinds work against middleware layers. Without
a clear technical moat beyond current features, Downlink may struggle as incumbents improve native
tooling. A solo founder in a middleware business also faces significant execution risk at scale.

**Verdict:** High-potential infrastructure bet with meaningful execution risk. Appropriate for a
small initial investment with milestone-gated follow-on tied to customer and ARR milestones.

---

## 11. Risk Factors

| Risk | Severity | Likelihood | Notes |
|---|---|---|---|
| Provider commoditization | High | Medium | OpenAI and Anthropic could build native routing and optimization |
| Solo founder scaling | High | Medium-High | One person limits sales, product, and operations simultaneously |
| Margin compression | Medium | Medium | Falling LLM prices reduce available spread |
| Open-source competition | High | Medium | LiteLLM is free, maturing, and well-supported |
| Customer concentration | Medium | Unknown | Early-stage single-customer dependency is plausible |
| Performance claim verification | Medium | Unknown | 3x speed and 20%+ accuracy improvements need third-party validation |

---

## 10 Questions for the Founder

1. What is your current ARR or MRR, and what does month-over-month growth look like over the
   past six months?

2. Can you share verifiable case studies demonstrating the 3x latency improvement and 20%+
   accuracy gain? What is the measurement methodology, and under what conditions do these
   numbers hold or break down?

3. How does rate-limit expansion work technically — are you pooling customer API keys, maintaining
   your own provider agreements, or using a different mechanism — and what are the compliance
   and Terms of Service implications with LLM providers?

4. Who are your three largest customers by spend, what use cases are they running, and what does
   their churn and expansion behavior look like over time?

5. How does the automated fine-tuning pipeline function without customer-labeled data? What is
   the source of training signal, and how do you prevent model drift or accuracy degradation?

6. OpenAI and Anthropic are both investing in native fine-tuning automation and managed inference.
   What is your defensible moat in a world where providers offer these capabilities directly at
   lower cost?

7. What is your current cost structure? What is gross margin per API call, and at what volume
   does the business become sustainably profitable?

8. As a solo founder, who are the first two hires you would make with new capital, and why those
   roles specifically?

9. What is your average time-to-activation from signup to first production API call, and what
   does the onboarding funnel look like at each conversion step?

10. Do you have preferred pricing agreements with any LLM providers, or are you purchasing API
    capacity at the same rates as your customers? How does this affect gross margin at scale?
