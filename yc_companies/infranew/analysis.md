# Investment Memo: infra.new (LaunchFlow)

**Company:** infra.new / LaunchFlow
**Slug:** infranew
**Batch:** YC W23
**Stage:** Early / Pivoting (note: infra.new shut down June 30, 2026)
**Location:** Not disclosed
**Founded:** 2023
**Team Size:** 3
**Website:** https://infra.new (now redirecting; pivoting to new direction)

---

## 1. Industry Reality and Underlying Pain

Cloud infrastructure configuration is a chronic source of developer frustration, cost overruns, and security risk. AWS, GCP, and Azure each expose thousands of configuration options across hundreds of services, with pricing models that are notoriously opaque and infrastructure-as-code tooling (Terraform, Pulumi, CloudFormation) that requires significant expertise to use correctly. The median engineering team deploying to cloud spends meaningful time on infrastructure work that is not core to their product -- and makes costly mistakes along the way, both in security posture and in cloud spend.

The cost dimension alone is significant: most cloud customers overprovision relative to actual usage, and many services run with suboptimal pricing configurations (wrong instance types, redundant data transfer, unused reserved capacity). The tooling to diagnose and fix these issues exists but requires expertise most teams do not have in-house.

For Python developers specifically -- a large and growing segment of the cloud customer base driven by the growth of ML and AI workloads -- the gap between the Python programming model and the YAML/HCL-centric configuration languages of Terraform and Pulumi has been a persistent friction point. LaunchFlow's original positioning was a Terraform/Pulumi alternative for Python developers.

---

## 2. Why This Problem Deserved a Company (and What Changed)

The AI-native cloud configuration thesis -- that an AI agent could translate plain-language infrastructure requirements into validated, cost-optimized cloud configuration -- was well-timed to the 2023-2024 wave of developer AI tooling adoption. With LLMs capable of generating Terraform or CloudFormation templates, the value proposition of an "AI copilot for cloud DevOps" was legible to developers and plausible as a workflow improvement.

However, the company has publicly announced the shutdown of infra.new as of June 30, 2026. The shutdown message notes: "This is not the end for LaunchFlow -- we are taking what we learned into a shared workspace for internal tools and agents, starting with local government." This signals a deliberate pivot away from the cloud infrastructure copilot thesis, likely driven by go-to-market challenges (developer tools monetization is structurally difficult), competitive dynamics (AWS, GCP, and Azure invested heavily in their own AI-assisted configuration tools), or insufficient product-market fit.

This memo assesses the company as of the shutdown announcement and notes the pivot as the primary open question for a prospective investor.

---

## 3. What Customers Did Before

Developers and platform engineers configured cloud infrastructure using: native cloud consoles (click-ops, error-prone and non-reproducible); infrastructure-as-code tools (Terraform most prominently, with Pulumi as a growing alternative for code-first teams); CDK for AWS-specific teams; and vendor-specific tooling. Cost optimization relied on AWS Cost Explorer, third-party tools (CloudHealth, Spot.io, Cloudability), and periodic manual audits. For Python-native teams, the mismatch between application code and infrastructure configuration language was a recurring workflow friction.

---

## 4. Product Mechanics (as of shutdown)

Based on public materials, infra.new offered:

- **Natural language to cloud configuration**: Describe infrastructure requirements in plain English; the agent generates valid cloud configuration (Terraform, CloudFormation, or native SDK).
- **Cost estimation**: Detailed cost projections before deployment, helping teams understand spend implications of their configuration choices.
- **System diagrams**: Visual representation of the proposed architecture.
- **AI-driven optimization**: Analysis of existing configuration to identify cost reduction and performance improvement opportunities.
- **Multi-cloud support**: AWS, GCP, and Azure.
- **No-signup trial**: Users could try the product at infra.new without creating an account, lowering the barrier to initial engagement.

The earlier LaunchFlow product positioned as a Python-native infrastructure framework, suggesting the company had technical depth in the language-specific infrastructure configuration problem before pivoting to the broader AI copilot positioning.

---

## 5. Key Wedge and Differentiation

The original differentiation was the Python-first infrastructure model (vs. HCL/YAML-first), targeting the large and growing Python developer base. The AI copilot layer added natural language as an additional interface on top of this. The no-signup trial was a genuine go-to-market differentiator for developer tools, reducing friction to initial adoption.

The founders' background (Google[X], Verily/Google Life Sciences) suggests genuine infrastructure engineering depth -- both Josh Tanke and Caleb Van Dyke built ML infrastructure and real-time data processing systems at Alphabet, credible signal for understanding the problem space from the inside.

However, the shutdown suggests the differentiation was not sufficient to build a durable competitive position, likely because the major cloud providers moved quickly to offer AI-assisted configuration (AWS Q Developer, GCP Duet AI, Azure Copilot) and because the monetization path for developer tools at this price point is structurally difficult.

---

## 6. Customer Profile (original)

Target customer was a developer or small engineering team deploying applications to AWS, GCP, or Azure -- particularly Python-native teams (ML engineers, data scientists, backend developers) who found Terraform and similar tools overly complex. The appeal was to engineers who needed production-quality infrastructure configuration without dedicating bandwidth to infrastructure specialization.

The target was cost-sensitive (the free trial model suggests a bottom-up, individual developer adoption motion) and technically sophisticated enough to evaluate infrastructure configuration quality, but not so specialized as to have a dedicated DevOps or platform engineering function.

---

## 7. Business Model and Pricing

Not publicly disclosed for infra.new at the time of shutdown. The earlier LaunchFlow product had developer-tier pricing typical of infrastructure tooling (likely freemium with paid tiers for enterprise features). The no-signup trial model suggests a product-led growth motion with conversion to paid based on usage or team-size thresholds.

Developer tools monetization is notoriously difficult: individual developers adopt for free, enterprise procurement requires IT and security review, and the middle tier (growth-stage startups) is competitive for every developer tool vendor. The structural challenge of monetizing a developer infrastructure tool against hyperscaler competition is the likely root cause of the shutdown.

---

## 8. Competitive Landscape

The cloud infrastructure copilot space became significantly more competitive during infra.new's operating period:

- **AWS Q Developer** (formerly CodeWhisperer): Infrastructure configuration assistance integrated natively into the AWS console and CLI.
- **GCP Duet AI / Gemini for Google Cloud**: AI-assisted infrastructure configuration and code generation within the GCP environment.
- **Azure Copilot**: Microsoft's AI assistance layer across Azure services.
- **Pulumi AI**: Pulumi's own AI-assisted infrastructure generation, directly competitive with the natural language configuration angle.
- **Terraform Copilot (HashiCorp/IBM)**: AI assistance within the Terraform ecosystem.
- **Other startups**: Firefly, Env0, Spacelift, and others in the infrastructure automation space.

The hyperscaler competition is particularly challenging because AWS, GCP, and Azure can offer AI configuration assistance at zero marginal cost to customers already paying for cloud services, creating a structural pricing disadvantage for independent tools targeting the same workflows.

---

## 9. Expansion Path (the Pivot)

The company's stated next direction -- "a shared workspace for internal tools and agents, starting with local government" -- represents a significant pivot from cloud infrastructure tooling to government technology. This is an unusual and potentially interesting direction:

- Local government is a chronically underserved software market with genuine need for internal tool automation and workflow digitization.
- Government procurement is slow but contracts are durable and often multi-year.
- The internal tools framing may draw on learnings from LaunchFlow about the workflow automation value proposition.
- The founders' experience building ML infrastructure at Alphabet (which has government cloud contracts) may inform their understanding of the government technology stack.

However, govtech is a very different go-to-market from developer tools: longer sales cycles, different buyer personas (city officials vs. engineers), procurement regulations, and potential RFP requirements. Whether a 3-person team can navigate this successfully is the central open question.

---

## 10. What Is Missing from Public Data

- The specific reasons for the infra.new shutdown -- whether this was product-market fit failure, financial constraint, or a strategic decision to pursue a better opportunity.
- Metrics from the infra.new period: user count, conversion rate, ARR at shutdown, and NPS from active users.
- The current state of the LaunchFlow framework (GitHub: github.com/launchflow) -- whether it has an active community and whether that community becomes a go-to-market asset for the pivot.
- Concrete details about the govtech pivot: what specific problem are they solving for local government, which city or county is the first design partner, and what is the expected revenue model.
- Whether the founders have raised additional capital post-YC W23 to fund the pivot, or whether they are operating on remaining reserves.
- Why local government specifically -- whether this is driven by a specific insight from a customer conversation or from the founders' personal network.

---

## 11. Founder Interview Questions

1. infra.new shut down after approximately three years of operation. What was the single most important thing you learned about why the market did not develop the way you expected, and how has that shaped the decision to pivot toward local government?

2. The new direction is described as "a shared workspace for internal tools and agents, starting with local government." What is the specific problem you are solving for a local government -- a city, county, or state agency -- and who is the buyer?

3. Your infrastructure experience (Google[X], Verily, real-time ML pipelines) is excellent background for developer tools. How does it translate to the govtech space, where the buyer is a city administrator rather than an engineer?

4. The LaunchFlow GitHub repository still exists. Is there an active developer community around the framework, and does that community represent a go-to-market asset for the new direction or a liability that pulls your attention backward?

5. Developer tools monetization against hyperscaler competition is structurally hard. What is different about the local government market that gives you confidence you can build a sustainable revenue base there?

6. Government procurement is notoriously slow. How are you sustaining a 3-person team through the 12-18 month sales cycles common in govtech, and what is your runway?

7. "Starting with local government" implies a sequenced expansion. What does the broader vision look like -- are you building a govtech company, or is local government a wedge into a larger market?

8. The infra.new landing page now serves a shutdown message. Have any of your former users reached out about what is next, and what feedback have you gotten from the developer community about the pivot?

9. What did you build during the LaunchFlow period that you are most proud of technically, and how does that capability carry forward into the new direction?

10. Three-person founding team pivoting into an entirely new market. What is the thing that could most plausibly cause this pivot to fail, and what are you doing to mitigate it?
