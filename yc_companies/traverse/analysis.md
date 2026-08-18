# Traverse — Investment Memo

**Batch:** W26 | **Stage:** Pre-seed / Seed | **Location:** San Francisco | **Team:** 1
**Tagline:** Research lab solving non-verifiable work

---

## 1. Industry Reality and Underlying Pain

The frontier AI labs — OpenAI, Anthropic, Google DeepMind, xAI, Meta AI — are engaged in an arms race to build models capable of performing economically valuable work autonomously. The model training process depends critically on data: the quality, structure, and coverage of training data determines the ceiling of what a model can learn to do.

For deterministic domains — mathematics, coding, formal logic — reinforcement learning has produced striking results. AlphaCode, o1, and DeepSeek-R1 demonstrate that models can achieve superhuman performance in code generation and mathematical reasoning because correctness is verifiable: a program either compiles and passes tests or it does not; a proof either holds or it does not. This verifiability creates a clear reward signal for RL training, and the scaling laws have proven powerful.

The fundamental unsolved problem: most economically valuable work is not deterministic. Writing a persuasive legal brief, diagnosing an ambiguous medical case, negotiating a complex deal, designing a go-to-market strategy, editing a technical document to match a specific voice — these are tasks where quality depends on judgment, context, taste, and expertise. There is no ground truth. Multiple outputs can be valid. Quality is inherently comparative and contextual. Current training methods that depend on human raters applying rubrics to synthetic outputs produce models that perform adequately on these tasks but cannot reach superhuman capability, because the training signal is too coarse and the data is too artificial.

The pain: frontier AI labs know this gap exists. They have the compute, the researchers, and the architecture. What they lack is the data: real experts operating in real environments, with their reasoning process preserved in a format that creates actionable training signal for non-deterministic work. That class of data does not exist at commercial scale. Traverse is building it.

---

## 2. Why This Problem Deserves a Company Now

The timing is driven by the frontier:

**The deterministic wall has been hit.** Models trained on code and math have shown stunning capability gains, but the gains in genuinely ambiguous, judgment-dependent tasks have been slower and less consistent. Lab researchers understand that the next capability frontier is non-deterministic work, and the data problem is the bottleneck.

**Labs are actively seeking training data partners.** The infrastructure for large-scale RL training is mature; what is missing is the data. Labs have demonstrated willingness to pay for specialized training data (Anthropic, OpenAI, and Google have all made public investments in data quality initiatives). A company that can reliably produce expert-in-context behavioral data is a natural partner.

**The regulatory and ethical landscape favors specialized data creators.** Scraping public internet data at scale is increasingly constrained by copyright litigation and regulatory action. Clean, consensually produced training data from verified experts is more valuable and less legally exposed than scraped alternatives.

**The research lab framing is defensible.** By positioning as a research lab rather than a data vendor, Traverse attracts a different quality of talent (researchers who want to solve hard problems, not ops teams filling annotation quotas) and a different level of partner engagement (labs engage research collaborators differently than vendor procurement).

---

## 3. What Customers Did Before

Frontier AI labs have approached the non-deterministic training data problem through several inadequate methods:

- **Human rating at scale (RLHF):** Hiring large contractor workforces (Scale AI, Surge AI, Remotasks) to rate AI outputs on quality rubrics. This captures preferences but not the reasoning process behind expert judgment. The signal is low-resolution and frequently gameable (raters choose the longer or more confident-sounding answer regardless of actual quality).
- **Synthetic data generation:** Having frontier models generate training data for slightly less capable models, or using adversarial approaches (Constitutional AI, self-play). This bootstraps capability but is limited by the ceiling of the generating model — you cannot produce superhuman data with a human-level model.
- **Expert annotation partnerships:** One-off arrangements with domain professionals (doctors annotating medical transcripts, lawyers reviewing legal reasoning). These are expensive, slow to scale, and produce decontextualized outputs (an expert answering a prompt, not an expert doing real work).
- **Academic partnerships:** Labs collaborate with universities to access expert judgment in structured research settings. Valuable but slow, and the academic environment does not capture real commercial work context.

The core deficit: none of these approaches capture what Traverse describes as the critical missing ingredient — "real experts operating inside real environments and preserving the reasoning process that leads to their decisions." The difference between an expert answering a contrived prompt and an expert doing real work in their actual context is the difference between an actor playing a surgeon and a surgeon doing surgery.

---

## 4. Product Mechanics

Traverse's product is described at a high level: RL environments and training data for frontier AI labs that enable models to acquire "taste, judgment, and long-horizon work" in non-deterministic domains.

Based on the public description, the approach involves:

- **Real environment capture:** Deploying instrumentation in real professional workflows — legal, healthcare, sales, writing, strategic decision-making — to capture expert behavior in context rather than in response to artificial prompts.
- **Reasoning process preservation:** Capturing not just what the expert decided but the process by which they arrived at the decision — the intermediate steps, the alternatives considered, the context used.
- **RL environment construction:** Wrapping this captured data into RL training environments that allow models to learn by attempting the task, receiving feedback based on comparison to expert trajectories, and iterating.
- **Non-verifiability framework:** The company's core thesis is that "tasks that appear ambiguous become verifiable when enough information is captured about the situation, the constraints, and the reasoning behind expert decisions." This suggests they are building context-rich evaluation frameworks that make non-deterministic work tractable as an RL problem.

The product is in research mode — the company has one founder (Lance Yan) and is backed by Jared Friedman at YC (a technical GP with deep ML background), suggesting the product is at a very early stage where the research thesis is being validated before scaling.

---

## 5. Key Wedge and Differentiation

The wedge is the non-deterministic domain gap: Traverse is the only company (in their framing) systematically building the data infrastructure to make non-deterministic work learnable at the RL level.

The differentiation levers:

- **Research lab credibility:** The framing as a research lab rather than a data vendor attracts serious researchers and serious lab partners. The quality of the data produced by researchers thinking carefully about the epistemology of judgment is categorically different from annotation done at scale by low-cost contractors.
- **Methodology specificity:** The thesis that non-verifiable work becomes verifiable with sufficient context is a specific, falsifiable claim. If Traverse can demonstrate this empirically — show that their evaluation framework produces consistent, high-quality training signal for a specific task domain — they have a defensible methodology that is not easily replicated.
- **Founder positioning:** Lance Yan's public biography is minimal ("Seeking truth"), but the W26 batch and Jared Friedman partnership suggest he has the technical credibility to make this thesis credible to frontier AI researchers.
- **First-mover in a nascent market:** There is no established market for non-deterministic RL training data. The first company to demonstrate results will have significant first-mover advantage in a market that, if the thesis is correct, will be worth hundreds of millions of dollars annually.

---

## 6. Customer Profile

**Primary customers:** Frontier AI labs with active RL training programs and specific capability targets in non-deterministic domains. This is a small, well-defined set of buyers: OpenAI, Anthropic, Google DeepMind, xAI, Meta AI, Mistral, Cohere, and a small number of well-capitalized startups pursuing frontier capability development.

**Secondary customers:** Enterprise AI teams at large companies building proprietary models fine-tuned for specific professional domains (law firms building legal reasoning models, healthcare systems building clinical decision models, financial institutions building trading decision models).

**Buyer persona:** Research leads and heads of training data at frontier labs; AI capability researchers responsible for specific task domains; VP of AI at enterprise companies building specialized models.

**The sale:** This is a research partnership, not a software procurement. The relationship likely involves close technical collaboration, co-authorship of research findings, and custom environment design for the lab's specific capability targets. The sales cycle is long and relationship-driven — trust in the methodology precedes any transaction.

---

## 7. Business Model and Pricing

The business model is almost certainly a hybrid of research contracts and data licensing:

- **Research contracts:** A frontier lab pays Traverse to design and execute a data collection and RL environment construction program for a specific capability domain. These are likely large, milestone-based contracts in the $500K–$5M range per engagement, similar to how research labs contract with specialized AI safety or alignment firms.
- **Data licensing:** Packaged datasets from completed programs sold to multiple labs or enterprise customers. A "legal reasoning expert trajectory dataset" produced for one customer could be licensed to others with appropriate rights management.
- **Ongoing RL environment access:** Subscription or API access to the evaluation and RL environments, where labs can run models against the environment and receive training signal continuously as they iterate.

The ceiling is very high: frontier AI labs spend hundreds of millions of dollars annually on training data. A company that proves out a reliable methodology for non-deterministic training data has a large addressable market with high willingness to pay from a small number of extremely well-capitalized customers.

---

## 8. Competitive Landscape

**Scale AI:** The dominant player in AI training data. Has extensive infrastructure for annotation at scale but is fundamentally a human-in-the-loop annotation platform — the methodology is rubric-based rating, not context-rich expert environment capture. Scale has the relationships and distribution but not the research methodology Traverse is building.

**Surge AI, Remotasks, Labelbox:** Similar to Scale — annotation infrastructure, not expert-in-context behavioral data.

**Imbue, Adept:** AI research labs focused on building models that can perform long-horizon tasks; they are building training methodology internally rather than as a commercial data product.

**Coactive AI, Gretel:** Synthetic data and AI data infrastructure companies; focus on structured/multimodal data rather than expert behavioral data.

**Academic research groups:** Reinforcement learning from human feedback (RLHF) researchers at Stanford, MIT, Berkeley; publish methodology but do not commercialize it as a production-grade product.

**Traverse's position:** There is genuinely no close competitor in the exact space Traverse is occupying — real expert environments for non-deterministic RL training. The risk is that Scale AI or a frontier lab itself decides to build this capability internally and moves quickly with their existing resources.

---

## 9. Expansion Path

**Phase 1 (current):** Validate the core methodology — prove that context-rich expert behavioral data produces meaningfully better training signal for a specific non-deterministic domain (likely writing or legal reasoning, based on domain tractability).

**Phase 2:** Partner with one frontier lab on a structured research program in the validated domain. Use the results to publish research (establishing scientific credibility) and to demonstrate commercial proof of concept.

**Phase 3:** Expand domain coverage — each new domain (healthcare, sales, strategic decision-making) is a new product with new expert communities to instrument. The methodology should generalize; the domain-specific data collection is the work.

**Phase 4:** Build the RL environment as a service — a continuous evaluation and training environment that labs can use to iterate their models against expert trajectories in a given domain without Traverse needing to produce new data for each iteration.

**Phase 5 (long-term):** If the thesis is correct and non-deterministic work becomes tractable through their methodology, Traverse becomes essential infrastructure for the next generation of AI capability development — the data layer that enables superhuman performance in professional domains.

---

## 10. What Is Missing from Public Data

- **Concrete methodology:** The thesis is clearly articulated, but the specific technique for making non-verifiable work "verifiable" through context is not described. This is the core intellectual property and the crux of the investment thesis — without knowing the methodology, it is impossible to assess whether it works.
- **Domain selection:** Which specific domain is Traverse starting in, and why? The choice of initial domain will determine the first customer conversations and the speed of validation.
- **Lab partnerships:** Has any frontier lab signed a letter of intent or research agreement? A pre-commercial partnership with Anthropic or OpenAI would dramatically validate the thesis.
- **Team composition plan:** The company has one founder. Building expert environment instrumentation across multiple professional domains requires researchers with deep domain expertise (a legal researcher is not an ML researcher). What is the hiring plan?
- **Differentiation from Scale AI:** Scale AI has recently moved toward more sophisticated annotation methodologies. What specifically does Traverse do that Scale cannot replicate with its existing infrastructure and customer relationships?
- **Revenue model clarity:** Is this a data product company or a research lab that commercializes research outputs? The answer determines the capital requirements, the talent profile, and the exit path.

---

## 11. Founder Interview Questions

1. Can you describe in specific, technical terms what you mean by "making non-verifiable work verifiable through context" — what does the context capture mechanism look like, how do you instrument a real expert environment, and what is the evaluation framework you have designed?

2. What domain are you starting in, and what specifically makes it the right first domain — is it tractability of instrumentation, strength of your personal network in that expert community, or proximity to a specific lab's stated research priorities?

3. Have you had technical conversations with researchers at any frontier AI lab, and what was their reaction to the methodology — do they see the gap you are describing the same way you do, and is there appetite to fund a research partnership?

4. Scale AI has the customer relationships and the infrastructure. What is your theory of why the frontier labs would prefer to work with a two-person research lab over Scale on this specific problem — what do you have that Scale cannot replicate?

5. The company has one founder. Building expert behavioral data across professional domains requires both ML research expertise and deep domain expertise (legal, medical, financial). What is your team-building plan for the next 12 months, and how are you thinking about the researcher profile you need?

6. What is the path to your first dollar of revenue, and what milestone do you need to hit to get there — is it a published paper, a demo environment, a proof-of-concept dataset, or a specific capability improvement you can show in a lab partner's model?

7. If the thesis is correct and non-deterministic RL data is the bottleneck, every frontier lab will want to build this capability internally once the methodology is proven. How do you maintain a commercial position once the approach is validated and well-understood?

8. What does a research contract with a frontier lab look like in practice — who at the lab would you engage with, what would the deliverable be, and how long would the project take from agreement to usable training data?

9. How does your approach to expert environment instrumentation handle privacy and consent — the behavioral data you are collecting from real professionals in real environments raises significant ethical and legal questions about who owns the data and who can use it for training.

10. Jared Friedman at YC is a technical partner with deep AI background. What specifically about the technical or market thesis did he push back on, and how did those conversations sharpen your approach?

