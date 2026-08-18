# Ashr — VC Analyst Investment Memo

**YC Batch:** W26 | **Location:** San Francisco, CA | **Category:** AI, Developer Tools, Agent Testing
**Team:** 2 | **Founded:** 2025 | **Website:** https://ashr.io
**Data Confidence:** Medium — clear YC profile and detailed website with product descriptions, customer quotes (anonymous but specific), and technical positioning; no public funding beyond YC; very early stage with 2-person team

---

## Industry Reality and Underlying Pain

AI agents — software systems that use large language models to autonomously take actions, call tools, and complete multi-step tasks — are being deployed in production at a rapidly growing number of companies. But the testing and quality assurance practices for agents are dramatically behind the maturity of traditional software testing. When a conventional software function is written, it produces deterministic outputs from defined inputs; you write a unit test that asserts specific outputs and the test either passes or fails. This predictability is the foundation of software reliability. AI agents do not work this way. The same user query may produce different tool call sequences on different runs; the agent's behavior depends on context, on the state of external systems it interacts with, on the specific phrasing of instructions, and on latent properties of the underlying model. Testing an AI agent with traditional methods — writing a handful of assertions about expected outputs — catches only a fraction of the failure modes that occur in production.

The failure modes specific to AI agents are qualitatively different from conventional software bugs. An agent might complete a task technically (reach a final state) but produce outputs with errors in judgment, inconsistent with business rules, or misaligned with the user's actual intent. An agent might work correctly in the 80% of cases that look like training examples but fail silently on edge cases that no one thought to test. An agent might produce responses that are individually correct but inconsistent with each other — giving different answers to the same question in different sessions. These failures are caught by users in production, which damages trust in the product and creates costly remediation cycles. For enterprise AI deployments, where agents are taking consequential actions — sending emails, updating records, generating documents — silent failures carry direct business risk.

The engineering community does not yet have established practices for AI agent quality assurance. The evaluation frameworks that exist (LM-Eval, HellaSwag-style benchmarks, custom internal evals) were designed for model-level evaluation, not for evaluating agent behavior across the specific user journeys and tool call sequences relevant to a particular product. Most companies building agent products write a small number of manual test cases and rely on periodic internal testing — which is both insufficient and time-consuming for engineering teams already stretched by the pace of AI development.

## Why This Problem Deserves a Company Now

The AI agent deployment wave is happening now. Every major technology company and a growing number of enterprises are deploying LLM-powered agents in production — customer service agents, document processing agents, coding agents, data analysis agents. The testing gap is not theoretical; it is actively causing production failures at companies that have shipped these products. The category of "AI evals and testing platforms" is emerging in real time, and the companies that establish early tool and brand recognition in engineering teams at the moment when testing practices are being defined will have lasting distribution advantages.

The founding team's background is directly relevant: Shreyas Kaps has built AI agents in finance and DevOps for two years, which means he has experienced the testing problem personally. Rohan Kulkarni built AI-powered workforce management software (co-founder of Ask Geri, acquired). Both founders have built the type of products that Ashr is designed to test, which gives them credibility with their user base and genuine understanding of the failure modes they are solving.

## What Customers Did Before

Before tools like Ashr, engineering teams building AI agents addressed testing through a combination of ad hoc approaches. Manual testing — developers or QA engineers running the agent through a curated set of test scenarios by hand — was the default but did not scale and missed edge cases. Custom eval scripts — small Python scripts that sent a batch of test inputs to the agent and checked outputs against manually written expectations — were used by more sophisticated teams but required significant maintenance as the agent changed. Some teams used general-purpose LLM evaluation frameworks (Ragas, DeepEval, PromptFoo) that could score individual outputs against rubrics but were not designed for multi-step agent workflows with tool calls. Production monitoring — analyzing logs after the fact to find failures — was the final backstop, but by definition caught problems only after they had affected real users.

The customer quotes on Ashr's website capture the pre-Ashr state precisely: research agents that needed to be fine-tuned on specific tool sets but lacked a testing infrastructure to validate the fine-tuning; EHR workflow agents at medical clinics that needed to be tested across diverse patient scenarios before deployment; AI models used for world model evaluation that needed to be benchmarked accurately.

## Product Mechanics

Ashr operates in two related modes based on its website's current positioning. The first is the original product described in the YC profile: a multi-modal testing and evals platform that generates realistic user journeys through an agent's tool calls, results, and questions, then runs large numbers of these synthetic user stories to catch errors, inconsistencies, and failures. This is distinct from single-test generation — Ashr generates statistically meaningful volumes of authentic-seeming interactions across the agent's behavior space, covering combinations that manual testing would miss. The platform supports voice, text, image, file generation, and multimodal inputs, suggesting it can test agents across different interaction modalities.

The second mode — which appears to be the evolved or pivoted product positioning based on the website's current content — is a custom model training and fine-tuning service: Ashr captures the corrections that domain experts make to AI agent outputs, uses those corrections as training signal, and post-trains an open-weight model on the customer's own data within the customer's cloud environment. The customer owns the resulting model weights. This positions Ashr as a "custom intelligence layer" builder — the tagline on the current website — rather than just an evaluation platform. The connection between the two: evaluation reveals where the agent fails; fine-tuning on expert corrections fixes those failures; the improved model is then re-evaluated. Ashr is positioning itself as the full cycle of improvement for AI agents, not just the testing step.

The customer's own infrastructure is emphasized: training runs in the customer's cloud, the weights are owned by the customer, and the Ashr engineers work inside the customer's environment. This is a significant trust and security feature for enterprise customers who cannot send sensitive data (patient records, financial data, proprietary documents) to a third-party cloud for model training.

## Key Wedge and Differentiation

The key wedge is the combination of evaluation and fine-tuning in a customer-owned deployment. Most AI evaluation tools are SaaS platforms that process data in the vendor's cloud; most fine-tuning services require sending data to the provider. Ashr's "all in your cloud, weights are yours" positioning directly addresses the data sovereignty and IP ownership concerns that are the primary barriers to enterprise adoption of AI training services. For a healthcare company that cannot send patient interaction data to OpenAI or an AI vendor, or a financial services firm with proprietary trading logic, this architecture is not a nice-to-have — it is a requirement.

The customer quotes suggest early traction in healthcare (20+ medical clinics) and finance/research contexts — both high-sensitivity environments where the in-cloud architecture is most valuable. This is a sensible beachhead: if Ashr can establish reference customers in healthcare and finance, the credibility transfers to other regulated and privacy-sensitive verticals.

## Customer Profile

The buyer is the Head of Engineering or VP of AI/ML at a company that has deployed AI agents in production and is experiencing quality issues or scaling concerns. The user is the AI/ML engineering team that manages the agent codebase. The evaluation profile: companies with enough AI agent deployment to have encountered real production failures, but small enough not to have built sophisticated internal eval infrastructure. Series B/C technology companies deploying AI in consequential workflows — healthcare, financial services, legal, enterprise software — are the most natural buyers. The security-first architecture specifically targets enterprise buyers who have data governance requirements that eliminate cloud-based alternatives.

## Business Model and Pricing

Ashr's pricing is not publicly disclosed. For a 2-person, early-stage company, pricing is almost certainly still being validated. The natural models are: a project-based consulting fee for the initial fine-tuning engagement (inferred from "our engineers work in your environment"), combined with a recurring subscription for the ongoing evaluation platform and model update cycles. Given the hands-on engineering service component, early deals are likely in the $50K–$300K range per customer for a full engagement (inferred). The SDK integration and testing platform could eventually be self-serve with a lower-price entry point, but the current positioning emphasizes the high-touch service model.

## Competitive Landscape

The AI evals and testing space is active and growing. Braintrust, LangSmith (from LangChain), Confident AI, and Patronus AI all offer LLM and agent evaluation capabilities, primarily as SaaS platforms. PromptFoo is an open-source evaluation framework with a growing community. On the fine-tuning side, Predibase, Modal, and Together AI offer fine-tuning services. The differentiator Ashr is trying to establish — customer-owned cloud deployment combined with expert-correction-driven fine-tuning combined with rigorous evals — has not been cleanly assembled by any of these competitors as a bundled service. The closest analogue might be a systems integrator engagement, but Ashr is trying to productize and systematize what SI firms do ad hoc.

The risk is from the model API providers themselves — OpenAI, Anthropic, and Google all offer fine-tuning services, and as their fine-tuning capabilities improve and become cheaper, the case for using a specialist intermediary weakens. However, the customer-owned deployment model, which these providers do not offer, remains a structural differentiator for privacy-sensitive customers.

## Expansion Path

The natural expansion is from agent testing and fine-tuning into a full MLOps platform for AI agents — covering training data management, model versioning, deployment monitoring, and continuous retraining. This is a broader product category with larger ACVs and more entrenched purchasing processes. A more immediate expansion is from custom model training engagements to a self-serve platform where customers can run evals and trigger fine-tuning cycles without Ashr engineers embedded in their environment — this would dramatically increase the addressable market by removing the high-touch friction. Vertical specialization in healthcare, financial services, or legal — where the data sovereignty requirements are highest and the willingness to pay is also highest — is another expansion path.

## What Is Missing from Public Data

The current revenue (if any beyond YC) and customer count are not public. The specific models that Ashr fine-tunes on (which open-weight base models, what size range) are not specified. The benchmark performance of Ashr-fine-tuned models versus baseline frontier models has not been published in a form accessible for external validation. The product appears to have pivoted or evolved from pure agent testing (the original YC launch description) toward custom model training (the current website positioning) — the reason for and success of this evolution is not documented. At 2 people, the capacity to deliver in-customer-cloud engineering services is inherently limited; the scaling model is not described.

## Founder Interview Questions

1. Your website positioning around custom model fine-tuning appears different from your original YC launch around agent testing — what prompted this evolution, and do you see these as one integrated product or two separate offerings?
2. "Our engineers work in your environment" is a significant delivery commitment for a 2-person team — how many concurrent customer engagements can you support, and what is the engineering constraint on growth?
3. The customer quote about "over 20 medical clinics" for EHR agent workflow improvement — can you say more about that customer, the use case, and the measured performance improvement?
4. You benchmark the custom model "head to head against your current frontier API, on a frozen set from your own data" — what is the typical performance delta you achieve, and are there cases where the fine-tuned model does not beat the frontier API?
5. Open-weight models you would post-train on (Llama, Mistral, Qwen, etc.) are evolving rapidly — how do you handle the retraining cycle as the base model improves, and does a customer benefit from upgrading their base model without losing the fine-tuned customization?
6. What is your current ARR or total contracted revenue, and what is the deal structure of your largest engagement?
7. Data governance in healthcare and finance is highly specific — HIPAA, HITECH, SOC 2, FedRAMP. What certifications or compliance posture does Ashr carry, and how do you handle BAAs with healthcare customers?
8. The evals platform — which you describe as "the testing platform behind every model we ship" — is available as a standalone product. Are you finding customers who want evals without fine-tuning, or does the market pull mostly toward the combined offering?
9. LangSmith, Braintrust, and others are well-funded and building rapidly in the eval space. What is your specific technical or go-to-market advantage against these better-resourced competitors?
10. At 2 people, what is the most important first hire you plan to make with YC funding, and why?
