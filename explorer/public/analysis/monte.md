# Monte - Investment Memo

**Batch:** S25 | **Location:** San Francisco, CA | **Team:** 3 | **YC Partner:** Jared Friedman
**Tagline:** Continual Learning for Agents
**Website:** trymonte.ai

---

## 1. Industry Reality and Underlying Pain

Enterprise AI deployments are converging on a structural ceiling: foundation models are general and static. Every session starts from scratch. A company deploying Claude or GPT-4 on its customer service workflows gets the same base model as every other company -- there is no organizational memory, no accumulation of institutional knowledge, no improvement derived from experience with that specific company's processes and edge cases. This is a fundamental mismatch between how enterprise software has always worked (specialized tools that learn the organization's data and processes) and how current AI applications behave (powerful generalists with no memory).

The economic consequence of static AI is compounding. Token costs scale with usage, but quality does not scale with time -- a company pays more each month for the same quality of generic intelligence. Meanwhile, the specific knowledge that would make AI genuinely transformative -- the company's unique workflows, terminology, decision patterns, and institutional heuristics -- sits in human heads and unstructured documents that the AI model can never internalize durably. Enterprise AI remains a productivity incrementor rather than a compounding organizational capability.

## 2. Why This Problem Deserves a Company Now

The problem is not new, but the solution became tractable in 2024-2025. Fine-tuning has been available since the early transformer era, but the cost, complexity, and instability of fine-tuning large foundation models made it impractical for most enterprise teams. The emergence of efficient fine-tuning techniques (LoRA, QLoRA, RLHF pipelines at reduced compute cost), the availability of open-weight models that can be specialized without API restrictions, and the accumulation of sufficient interaction data from first-generation enterprise AI deployments have collectively created a window where continual learning is both technically feasible and economically justified.

The timing also aligns with enterprise buyers' transition from AI experimentation to AI production. Organizations that deployed initial AI pilots in 2023-2024 are now confronting the fact that static models are not improving, and their AI spend is not generating compound returns. This creates a receptive market for a solution that frames AI as an asset that should appreciate over time, like a trained employee rather than a software subscription.

## 3. What Customers Did Before

Enterprise teams had limited recourse. They pursued prompt engineering, attempting to encode institutional knowledge in elaborate system prompts -- a brittle approach that breaks as context windows fill and fails to retain learning across sessions. They implemented Retrieval-Augmented Generation (RAG) systems, which allow the model to reference a document store but do not change the model's actual reasoning or internalize organizational patterns. They hired ML engineers to perform bespoke fine-tuning using proprietary data -- expensive, slow, requiring specialized expertise, and producing a static artifact that immediately begins to decay. Or they accepted that AI performance was good enough and continued paying for generic intelligence month after month.
## 4. Product Mechanics

Monte operates as an applied research lab that embeds with enterprise teams. Their platform implements a four-stage loop: Capture (instrumenting AI agents to collect interaction data, decisions, and outcomes in the production workflow), Measure (building evaluation systems that assess AI performance against real workflow metrics, not just model benchmarks), Train (applying post-training techniques -- fine-tuning, RLHF, preference learning -- to update the model based on accumulated operational data), and Compound (creating a flywheel where each deployment cycle produces a more capable agent than the prior one). The company describes itself as research-first and embedded with teams, suggesting a professional services or co-development model in early stage rather than pure self-serve software.

The platform's objective is to turn general foundation models into specialized agents that own proprietary intelligence -- not accessible to competitors, not dependent on API providers for differentiation. This is a significant pitch to enterprise buyers who worry about AI commoditization and vendor lock-in.

## 5. Key Wedge and Differentiation

The founding team's academic and research background is the clearest near-term differentiator: three Harvard graduates with research experience at Harvard AI labs, MIT Lincoln Lab, and NASA JPL. This is not a product team wrapping APIs; they have the depth to implement RLHF pipelines, design evaluation frameworks, and train models in ways that require graduate-level ML expertise. At a stage where the product is effectively a co-development engagement, founder technical credibility is a direct selling asset.

The embedded-with-your-team model also creates differentiation through relationship depth. Monte is not selling a SaaS tool; they are selling research-level expertise applied directly to a customer's specific workflow. This makes early engagements defensible -- a customer who has built evaluation infrastructure and a training pipeline with Monte's team has significant switching costs.

## 6. Customer Profile

The likely early customer is a mid-to-large enterprise that has already deployed AI agents in a structured workflow and is experiencing performance plateaus or efficiency ceilings. Candidates include financial services firms with AI-assisted underwriting or compliance workflows, healthcare organizations with AI clinical documentation systems, legal tech companies with AI contract review, or technology companies with AI-assisted code review and deployment. The buyer is a VP of AI, Head of ML Engineering, or Chief Data/AI Officer with sufficient technical sophistication to appreciate the continual learning value proposition and organizational authority to fund an embedded research engagement. Deal sizes are likely $200K-$1M+ annually given the applied research component.

## 7. Business Model and Pricing

No public pricing is available. Given the research lab framing and the book-a-demo gating, the model is likely a combination of a platform license fee plus a professional services/embedding fee for the initial co-development engagement. Over time, the business likely evolves toward a SaaS model as the platform matures -- customers self-serve the Capture, Measure, Train loop after the initial embedded setup. Annual contracts with milestone-based delivery are the expected commercial structure for early deals. The economics of applied research engagements are high-margin but not scalable; the evolution toward productized infrastructure is the critical strategic transition.

## 8. Competitive Landscape

The continual learning and post-training space is emerging but competitive. Weights and Biases provides experiment tracking and evaluation infrastructure but not training pipelines. Scale AI and Surge AI provide human feedback data collection for RLHF. Cohere, Mistral, and Hugging Face offer fine-tuning APIs. OpenAI and Anthropic are building fine-tuning capabilities for their own models. The key competitive question is whether Monte can maintain a position as a model-agnostic post-training infrastructure layer, or whether foundation model providers absorb the continual learning capability and commoditize it.

The deepest strategic risk is from foundation model providers themselves: Anthropic, OpenAI, and Google have strong incentives to build continual learning directly into their model APIs. Monte's defense is that open-weight model specialization creates a different value proposition -- proprietary intelligence that the enterprise fully owns rather than improved generic model performance rented from a vendor.
## 9. Expansion Path

The natural evolution of Monte's business is from applied research engagements to a productized platform. Once the core evaluation, memory, and post-training systems are mature enough to be self-configured by ML engineering teams without white-glove support, Monte can shift toward a developer platform model with pricing on compute, training runs, or evaluation API calls. Horizontal expansion across verticals is also natural -- the continual learning infrastructure problem is domain-agnostic; a financial services workflow and a legal document review workflow both need evaluation frameworks, memory systems, and training pipelines. A potential future product is a benchmark or evaluation marketplace where enterprises can test post-training approaches against standardized workflow metrics, which would serve as a lead-generation and credibility mechanism for the platform business.

## 10. What Is Missing from Public Data

The most significant unknown is whether Monte has paying customers and what those engagement structures look like. The description as an applied research lab and the embedded model suggest early-stage commercial activity. The team of three is extremely small for a company positioning as an enterprise research partner -- sales, customer success, and research depth cannot all be covered by three people simultaneously for long. The absence of any news coverage or funding announcements suggests the company is pre-revenue or in very early revenue. The technology claims -- continual learning and recursive self-improvement -- are ambitious and require significant validation; the gap between the aspiration and the working product is the central due diligence question. The founding team's depth in academic AI/RL research is clear, but enterprise-facing sales and customer success experience is not evident from the public profiles.

## 11. Founder Interview Questions

1. Do you have any paying customers today, and if so, what is the workflow they are using continual learning for and what measurable improvement has the customer seen in agent performance after one training cycle?
2. Recursive self-improvement is an extremely loaded term in AI safety circles. What specifically do you mean by it technically, and how does your system prevent training instability or reward hacking when agents learn from their own outputs?
3. Your model describes embedding with teams to build evaluation and training infrastructure. How many engineers does a typical engagement require on Monte's side, and how do you scale that if you close five enterprise deals simultaneously with a team of three?
4. Foundation model providers -- Anthropic, OpenAI, Google -- are building fine-tuning and personalization capabilities into their own APIs. What is the specific technical or commercial argument for why a customer should use Monte's post-training infrastructure instead of the provider's native fine-tuning?
5. You describe your platform as turning general models into proprietary intelligence you own. What does ownership concretely mean for a customer -- can they take the trained weights and run them on their own infrastructure, or is there a platform dependency?
6. Evaluation is described as one of your four core pillars. How do you define ground truth for evaluating an AI agent's quality on an enterprise workflow where there may be no clear right answer?
7. MIT Lincoln Lab and NASA JPL backgrounds suggest deep RL and systems experience. How much of the continual learning system is novel research versus applying known techniques (LoRA, DPO, RLHF) to enterprise contexts?
8. What is the profile of a customer who is NOT a good fit for Monte's approach today -- what prerequisite infrastructure, data maturity, or organizational capability does a company need before continual learning pays off?
9. The Compound stage of your loop implies performance improves over time. What does the performance trajectory look like empirically -- how many training cycles are needed before a customer sees statistically significant improvement, and what is the ceiling?
10. Given the research-lab positioning and embedded model, what is your plan for productization -- at what ARR threshold or team size does it become necessary to shift from white-glove research engagements to a self-serve platform, and what does that transition look like?