# Investment Memo: Guide Labs (YC W24)

**Tagline:** Frontier models and agents you can learn from, audit, and steer
**Batch:** W24 | **Founded:** 2023 | **Team:** 9 | **Location:** San Francisco
**Website:** guidelabs.ai | **YC Partner:** Nicolas Dessaigne
**Known Investors:** YC, Pioneer (accelerator), Tectonic Ventures, Lombard Street Ventures

---

## 1. Industry Reality and Underlying Pain

Artificial intelligence systems are making consequential decisions at scale, and the organizations deploying them cannot explain why. A loan is denied, a medical image is flagged, a legal document is drafted, a military target is assessed -- in each case, a foundation model produces an output, and the organization responsible for that output has no reliable mechanism to trace how the model arrived at it.

This is not a marginal problem. The fundamental failure mode of current large language models from an enterprise and regulatory standpoint is opacity. Models are trained on trillion-token corpora, encode knowledge in billions of parameters, and generate outputs through forward passes that, by design, do not preserve interpretable intermediate representations. When something goes wrong -- a hallucinated fact, a biased output, a response that violates policy -- there is no systematic way to identify which training data, internal representation, or input feature caused it.

Post-hoc explainability methods (LIME, SHAP, attention visualization, saliency maps) have been the academic community's answer to this problem for nearly a decade. They are approximations that estimate what a model was responding to, computed after the fact using a different model or analysis procedure. They carry a fundamental limitation: because the original model was never trained to make its reasoning inspectable, a post-hoc explanation is not guaranteed to faithfully represent the actual computation. It is an educated guess about an opaque process.

The consequence is that organizations operating in regulated industries -- healthcare, financial services, government, defense -- face a binary choice: either use capable but unauditable AI systems and accept the regulatory and liability risk, or avoid AI for high-stakes decisions and accept the competitive disadvantage. This is the pain Guide Labs is positioned to resolve.

---

## 2. Why This Problem Deserves a Company Now

The moment for inherently interpretable foundation models has arrived for three reasons that converge in 2024-2026.

Regulatory mandates are transitioning from voluntary guidance to enforceable requirements. The EU AI Act establishes a risk-tiered framework under which high-risk AI applications -- medical devices, credit scoring, employment decisions, critical infrastructure -- face mandatory transparency and explainability obligations. US regulatory agencies (the Fed's SR 11-7 guidance on model risk management, FDA guidance on AI/ML-based software) are similarly tightening expectations. Organizations deploying foundation models in regulated use cases cannot satisfy these requirements with post-hoc explanation methods; they need models built to be auditable from the training stage.

Foundation model capabilities have scaled to the point where an inherently interpretable model can be competitive on performance benchmarks. This was not true three years ago, when interpretability constraints imposed severe capability penalties. Guide Labs demonstrates with Steerling-8B that interpretability can now be a trained property of a competitive model. The performance data -- Steerling-8B achieving competitive results against models trained on 2 to 16 times more compute -- validates that the era of forced choice between interpretability and performance is ending.

The AI governance industry is forming. Chief AI Officer roles are proliferating. Enterprise AI governance platforms (Holistic AI, Arthur AI, Credo AI) are raising capital. The organizational infrastructure for AI compliance is being built, and it requires interpretable models as a foundational input. Guide Labs is positioned to supply the model layer that AI governance tools currently lack.

---

## 3. What Customers Did Before

Organizations with interpretability requirements have historically pursued one of several inadequate approaches.

Post-hoc explanation tools (LIME, SHAP, InterpretML) were adopted widely in the 2017-2021 period as the best available solution. Practitioners increasingly recognize their limitations: they are computationally expensive, they produce approximations, they can be manipulated to produce misleading explanations, and they have no guarantees of faithfulness to the model's actual computation.

Rule-based and traditional ML systems were the interpretability-by-design choice. Decision trees, linear models, and scorecard systems are genuinely interpretable but are also genuinely limited in capability -- they cannot match the language understanding, reasoning ability, or generalization of foundation models.

Avoidance was and remains the most common approach. Most organizations simply do not deploy AI systems in regulated, high-stakes decision contexts where they cannot explain the output. This represents a large pool of latent demand that only becomes addressable when an interpretable foundation model exists.

Fine-tuned black-box models with elaborate guardrails -- output filtering, confidence thresholds, human-in-the-loop review -- are the current state of the art for organizations that want to use foundation models in regulated contexts. They are partial mitigations that do not address the fundamental opacity problem and create operational overhead without achieving genuine auditability.

---

## 4. Product Mechanics

Guide Labs has produced two publicly known model systems and one product platform as of mid-2026.

Steerling-8B is the flagship: an 8-billion parameter inherently interpretable language model released in February 2026. The architecture introduces a concept module that operates on the transformer hidden state before the prediction head. The hidden state is decomposed into three components: supervised concepts (human-understandable topics that the model was explicitly trained to recognize, such as gradient descent, state elections, or Mediterranean cuisine), unsupervised concepts (additional structure the model discovers independently during training), and a residual term. Because the prediction head is linear over this decomposed representation, every output can be attributed exactly to its concept contributions -- not as an approximation but as an algebraic decomposition of the model's actual computation.

The interpretability interface this creates has three distinct capabilities. Input attribution identifies which tokens in the prompt most influenced the output, measured by replacing tokens with a learned blank token the model was trained to understand -- producing more faithful attributions than gradient-based saliency methods. Concept attribution identifies which internal concepts drove the output, providing a semantic layer of explanation that is human-readable rather than raw feature-space. Training data retrieval identifies which training examples the output most resembles, enabling provenance tracing from model output back to corpus source.

Beyond inspection, the concept structure enables control. Because each concept corresponds to a direction in the representation space that the model actively uses in computation, amplifying or suppressing a concept changes the model's behavior without any retraining or weight updates. This is qualitatively different from prompt-based steering and fine-tuning: it is direct intervention on the model's internal reasoning.

Atlas is the data infrastructure that makes Steerling possible. Guide Labs built an automated annotation pipeline that labeled a 1.1-trillion-token pre-training corpus -- spanning web text, scientific writing, and code -- with more than 33,000 human-understandable concepts at the token-span level. This annotation infrastructure is Guide Labs' core data moat: it required custom tooling (including a purpose-built high-performance dataloader), significant compute investment, and domain expertise to produce.

PRISM is a separate research model for training data prototyping -- identifying which training data is most relevant to a given model behavior. It represents a second line of technical capability with potential commercial applications in dataset auditing and data provenance.

Clarity, introduced in June 2026, is the product platform that wraps Steerling's capabilities for enterprise access. Based on the interpretability capabilities described above, Clarity likely provides API access to Steerling's three-axis attribution interface, concept steering functionality, and tooling for compliance audit workflows.

---

## 5. Key Wedge and Differentiation

The central differentiator is that Guide Labs' models are interpretable by construction rather than by retrospective analysis. Steerling-8B is trained with interpretability as a first principle embedded in the loss function and architecture, not explained after training completes. This distinction has material consequences: the explanations are guaranteed to faithfully reflect the model's computation, not approximate it.

The competitive moat from this approach compounds in two directions. On the capability side, Guide Labs' published scaling data shows that interpretability improves with scale: larger models route more of their prediction through supervised concepts, maintain cleaner concept separation, and better match concept labels. The technical advantage widens rather than narrows as models scale. On the data side, the Atlas concept annotation corpus (1.1 trillion tokens, 33,000+ concepts) is a proprietary training data asset that took substantial engineering and compute to create and cannot be replicated quickly by a competitor starting from scratch.

The concept steering capability -- changing model behavior by amplifying or suppressing internal concept directions without retraining -- is a capability that no current frontier model provider offers. For regulated enterprises that need to adapt model behavior to specific domain requirements, jurisdiction-specific constraints, or policy updates without full retraining cycles, this is a substantial operational advantage.

Team credibility is concentrated but deep. Julius Adebayo is a published ML researcher on interpretable AI systems, a community where Guide Labs' technical claims will be validated or refuted by expert reviewers. Publishing Steerling-8B as an open model enables external validation that builds trust that proprietary claims cannot achieve.

---

## 6. Customer Profile

The commercial opportunity is concentrated in three segments where interpretability transitions from a nice-to-have to an operational necessity.

Regulated industry AI deployments are the primary target. Healthcare AI applications (diagnostic assistance, clinical decision support, prior authorization), financial services AI (credit underwriting, fraud detection, market surveillance), and legal technology (contract analysis, discovery, regulatory review) all face explicit or emerging requirements for model explainability. The organizations operating in these verticals are sophisticated buyers with budget, procurement processes, and a defined regulatory problem that Steerling addresses structurally.

Government and defense procurement represents a second segment with particularly strong alignment. The US Department of Defense AI principles and NIST AI Risk Management Framework both emphasize auditability and explainability as requirements for AI systems in decision-relevant contexts. Defense contractors and government systems integrators building AI components for government contracts face these requirements directly. The Clarity platform, deployed in a classified or sovereign environment, would satisfy requirements that no black-box foundation model can meet.

AI safety and alignment research organizations represent a third, smaller but strategically important segment. Organizations funded to advance AI safety -- including research groups at major AI labs, academic centers, and government-funded research organizations -- need interpretability infrastructure to do their work. Steerling's concept steering capability is a research tool as well as a deployment feature.

---

## 7. Business Model and Pricing

No pricing is publicly disclosed, but the commercial architecture is readable from the product structure.

The Clarity platform API is likely the primary revenue mechanism. Enterprises building regulated AI applications call Steerling via Clarity for inference, attribution, and concept auditing, paying on a per-call or per-seat basis with volume tiers for higher-usage accounts.

Enterprise SaaS contracts for compliance-oriented customers who need audit trails, access controls, and dedicated support are the natural enterprise motion. Given the regulatory compliance positioning, contract structures similar to enterprise data governance software -- annual contracts in the $100K-$1M range depending on model usage volume and deployment complexity -- are plausible.

Research licensing for academic and AI safety organizations provides a lower-priced volume entry point that builds community and generates validation data for commercial claims.

Government and defense contracts, likely structured as multi-year service agreements with specific security clearance and deployment requirements, represent the highest-ACV segment. These require a government-specific GTM motion but justify premium pricing.

Open-sourcing Steerling-8B (as indicated by the TechCrunch coverage) is a developer acquisition strategy rather than a revenue model, creating community adoption and external validation that drives enterprise trust.

---

## 8. Competitive Landscape

Guide Labs is creating a new product category -- inherently interpretable foundation models -- with no direct incumbent.

Anthropic publishes mechanistic interpretability research (sparse autoencoders, feature visualization) that shares intellectual roots with Guide Labs. But Anthropic's deployed models are not inherently interpretable; their interpretability work is a research program, not a production deployment. The risk is that Anthropic or another well-resourced lab decides inherent interpretability is commercially important and dedicates training compute to building it. The counter-argument: replicating Atlas (1.1 trillion tokens, 33,000 concept annotations) and the institutional expertise to build the concept training pipeline represents a multi-year, multi-million-dollar head start.

Post-hoc explanation vendors (Arthur AI, Fiddler AI, Arize AI) address overlapping compliance use cases but operate on top of black-box models. They are potential partners -- Clarity's attribution interface could feed their monitoring dashboards.

Horizontal AI governance platforms (Holistic AI, Credo AI, IBM OpenScale) provide compliance workflow tooling but do not supply an interpretable model. They need a Steerling equivalent to fully satisfy regulatory requirements.

The most credible risk is a well-funded new entrant that recognizes the market and has compute to catch up. The Atlas data asset and research expertise create a meaningful but not permanent barrier.

---

## 9. Expansion Path

Scaling Steerling to larger parameter counts is the next technical milestone. Published scaling data shows interpretability improves with scale: a Steerling-70B would be more interpretable per unit of capability than Steerling-8B. At larger scale, Guide Labs competes directly with frontier models for regulated enterprise applications where interpretability is a hard requirement.

Domain-specific fine-tuned models represent a vertical product expansion: a healthcare Steerling trained on clinical literature with medical concept annotations, a legal Steerling trained on case law and regulatory text. These carry premium pricing justified by domain-specific interpretability and regulatory specificity.

The Clarity platform can expand from API inference to an end-to-end compliance workflow: model output auditing, concept monitoring dashboards, automated explanation generation for regulatory submissions, and drift detection when model behavior changes.

Open sourcing the dataloader (which Guide Labs has indicated is planned) and publishing research through academic channels is a developer community strategy that drives adoption, external validation, and talent attraction.

---

## 10. What Is Missing from Public Data

- **Funding raised beyond YC and seed investors:** Tectonic Ventures and Lombard Street Ventures logos appear on the site, but the round size and terms are not disclosed. Current runway and the milestone required to raise a Series A are unknown.
- **Clarity product details and pricing:** Clarity was announced June 2026 but no product specification, pricing, or customer list is public. Whether Clarity has paying customers and what the ACV is are critical unknowns.
- **Team composition beyond the founder:** Julius Adebayo is the sole named founder. A team of 9 at this stage of technical ambition requires deep ML research and engineering talent. Who is on the team?
- **Training compute strategy:** Steerling-8B was trained on 1x compute relative to peers trained on 2-16x. Scaling to 70B or larger requires substantial GPU budget. What is the compute partnership or cloud credit arrangement?
- **Commercial customer names:** No paying enterprise customers are named publicly. Investor logos appear on the site but not customer logos.
- **Open-source Steerling adoption metrics:** If Steerling-8B was open-sourced in February 2026, GitHub stars, downloads, and community engagement metrics would indicate developer adoption rate. These are not publicly surfaced.
- **PRISM commercial application:** PRISM identifies relevant training data, with potential applications in copyright compliance, dataset auditing, and training data provenance. Whether Guide Labs is pursuing these commercially is not clear from public information.

---

## 11. Founder Interview Questions

1. Steerling-8B achieves competitive benchmark scores at 1x compute versus peers trained on 2-16x -- what is the total training compute cost in GPU-hours and dollars, and what is your current GPU infrastructure and financing arrangement for training at larger scales?

2. Clarity was introduced in June 2026 -- how many paying customers does it have, what are they using it for specifically, and what is the current ACV range?

3. The scaling data shows interpretability improves with scale -- what is your timeline and compute budget for training a Steerling-70B, and what fundraising milestone are you targeting before you can run it?

4. Concept steering without retraining is a differentiated capability -- can you give a concrete example of an enterprise customer using concept steering to satisfy a specific regulatory or policy requirement, and how does the behavioral change compare to fine-tuning or RLHF on the same adjustment?

5. The EU AI Act high-risk category went into effect in 2025 -- have you had active conversations with companies that are currently non-compliant and considering Clarity as the solution, and what is the typical evaluation and procurement timeline?

6. Atlas annotated 1.1 trillion tokens with 33,000 concepts -- what is the coverage and annotation accuracy across different domains, and how does the concept library evolve when customers have domain-specific concepts (medical terminology, financial instruments, legal constructs) not well-represented in the existing library?

7. Open-sourcing Steerling-8B is a developer acquisition strategy -- what has been the community adoption since the February 2026 release in terms of downloads, derivative models, and inbound enterprise inquiries originating from the open-source release?

8. The team is listed at 9 people -- who are the key ML researchers and engineers beyond Julius, and what is your hiring plan for the next 12 months given the compute and research intensity required to scale the model?

9. PRISM identifies training data most relevant to model behavior -- is there a commercial application for this capability in data provenance, copyright compliance, or training data auditing beyond its use in interpretability research, and are you pursuing it?

10. What is the most plausible scenario in which a well-resourced competitor (Anthropic, Google DeepMind, Meta AI) decides that inherent interpretability is commercially important and builds toward it, and what is your specific plan for maintaining a durable advantage in that scenario?
