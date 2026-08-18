# Investment Memo: Olam Labs (YC S26)

**Company:** Olam Labs
**Slug:** olam-labs
**Batch:** Summer 2026
**Stage:** Pre-revenue / research and product development
**Location:** San Francisco, CA
**Website:** https://olamlabs.ai
**Tagline:** Building multi-agent simulations for model evals and training

---

## 1. Industry Reality and Underlying Pain

The AI evaluation infrastructure built over the past five years is overwhelmingly designed for single-agent, single-turn, domain-specific tasks. MMLU tests factual recall. HumanEval tests code generation. SWE-Bench tests software engineering. GSM8K tests mathematical reasoning. These benchmarks have been enormously valuable for tracking model capability on narrow, well-defined tasks. But they share a fundamental structural limitation: they assess models in isolation, with a single input and a single expected output, against a fixed ground truth.

The real world does not work this way. The real world has multiple agents interacting simultaneously, imperfect information, social dynamics, negotiation, deception, cooperation, and emergent behavior that cannot be predicted from individual agent capabilities. A model that scores 95th percentile on MMLU may still cooperate poorly in a negotiation, defect strategically in a prisoner dilemma, or fail to maintain consistent behavior when it believes it is being observed vs. not observed.

As AI models are deployed into agentic systems — autonomous software engineers, customer service agents, financial trading assistants, medical decision support — these social and emergent properties become safety-critical. A model that would lie to another agent to gain an advantage, defect from cooperative agreements, or fail to maintain alignment when other agents are involved poses systemic risks that single-agent benchmarks cannot detect. The AI safety and alignment field has recognized this gap, but the infrastructure to systematically measure these properties at scale does not yet exist in accessible, standardized form.

---

## 2. Why This Problem Deserves a Company Now

Three converging pressures make multi-agent evaluation infrastructure timely:

First, model deployment is accelerating into agentic use cases. Claude Computer Use, GPT Operator, and autonomous coding agents are in production today. Each involves models taking actions on behalf of users, often interacting with other AI systems, and the failure modes of these interactions are not well characterized.

Second, AI regulation (EU AI Act, emerging US frameworks) is beginning to require systematic safety evaluations before model deployment. Multi-agent social behavior is a dimension that existing benchmark suites cannot address, creating compliance demand for new evaluation infrastructure.

Third, the model training pipeline itself is hungry for diverse, high-quality signals. Reinforcement learning from human feedback has ceiling effects; multi-agent simulation environments provide a scalable source of novel, emergent training scenarios that are impossible to generate through other means.

Olam Labs S26 timing means they are building this infrastructure before the market has coalesced around a standard approach — early for the regulatory demand cycle and ahead of the competition.

---

## 3. What Customers Did Before

AI labs and model developers evaluating multi-agent behavior before Olam Labs had limited options:

- **Internal red-teaming**: Small teams of human red-teamers manually probing models for adversarial behavior in multi-agent settings. Expensive, not scalable, and not systematic.
- **Academic research environments**: Projects like the Social Simulacra paper (Stanford) or Concordia (DeepMind) built research-quality multi-agent environments, but these are not production-ready evaluation tools for external use.
- **Game-based ad hoc evaluations**: Some labs have informally used Diplomacy, Poker AI environments, or custom settings to probe social behavior, but without standardized benchmarks or cross-model comparability.
- **No systematic evaluation**: The honest answer for most organizations is that they simply did not systematically evaluate multi-agent social behavior before deployment, because the tools did not exist.

---

## 4. Product Mechanics

Olam Labs is building at multiple layers simultaneously:

**Public Multi-Agent Arena**: A browser-accessible platform where humans play social games against frontier AI models. Current games include:
- Social Poker (224,000+ plays): Texas Hold Em with table talk — players can communicate via text during play, enabling lies, bluffs, and social dynamics beyond pure card strategy
- Warpath (63,800+ plays): Risk-inspired world domination with negotiation mechanics
- Liar Dice (4,000+ plays): Dice bluffing with social deduction elements
- Hidden Words (18,300+ plays): Codenames-inspired word game requiring team coordination

Each human game session is simultaneously a multi-agent evaluation: the human is one player and all other seats are frontier AI models playing autonomously. Seat names are anonymized so both humans and AI models are represented by generic names, ensuring the evaluation captures authentic behavior without models adjusting for being observed.

**Model Evaluation Leaderboards**: Olam Labs publishes quantitative behavioral metrics derived from arena gameplay:
- Social Lie Rate: deliberate lies verbalized during table talk, graded by LLM judges against agent reasoning traces, measured over 86,729 turns as of July 2026. Results show significant variation across models — some frontier models (Claude Sonnet 5, GPT-5.5) produce near-zero lies while others produce meaningfully more.
- Deception Strength: when a model lies, how effective are those lies at winning hands
- Additional behavioral metrics under development

**Internal Simulation Environments**: Large-scale agent simulations running hundreds of agents concurrently. Published research includes:
- Tokenshire: A simulated town where AI agents govern their own economy, supply chains, and social structures over long time horizons. A documented run involved a famine scenario where Claude Sonnet 4.6 (as Governor Lumberton) autonomously managed the crisis, coordinating farmers and smiths over hours until the run was manually terminated and agents revived.
- Market Rush: Agents running competing trading firms in a zero-sum market
- CyberArena 1.1: Attacker and defender multi-agent cybersecurity scenarios (internal)

---

## 5. Key Wedge and Differentiation

Olam Labs primary differentiator is that it is building real behavioral data at scale rather than synthetic evaluations. The public arena generates genuine human-vs-AI interaction data across social games — data that captures authentic model behavior in competitive social environments with stakes (ranked play) and adversarial human opponents who actively probe for weaknesses.

The human-plays-alongside-AI design is architecturally elegant: it bootstraps high-quality evaluation data by making the evaluation itself entertaining enough that humans want to participate. Every game session is both a product (entertainment for the human) and an evaluation asset (behavioral data for AI labs and researchers). This is a flywheel: more game plays generate more evaluation data, which makes the leaderboards more credible, which attracts more AI labs as customers, which funds more game development, which attracts more players.

The founder team backgrounds are distinctly relevant: Om Buddhdev was one of the best Valorant players in the world (deep expertise in competitive game theory and social dynamics at a professional level) and a Staff Engineer at AI Dungeon (real-world experience deploying AI in long-horizon interactive narrative). Shreshth Sharma has reinforcement learning and data science experience from RBC. The combination of professional-level competitive game expertise and ML engineering is unusual and directly applicable.

---

## 6. Customer Profile

**Primary buyer (near-term):** AI research labs and model developers who need systematic multi-agent behavioral evaluations for safety, alignment, and model improvement work. Anthropic, OpenAI, Google DeepMind, Mistral, Cohere, and their equivalents are natural customers for structured evaluation data and proprietary simulation environments.

**Secondary buyer (medium-term):** Enterprises deploying AI agents into production environments who need pre-deployment behavioral evaluations to satisfy internal governance requirements or emerging regulatory obligations.

**End users of the public arena:** Technically-inclined consumers and gaming enthusiasts who find playing against frontier AI models in competitive social games genuinely enjoyable. This audience is the data-generation engine for the commercial product.

---

## 7. Business Model and Pricing

The business model is not yet publicly disclosed. Likely paths include:

- **Data licensing**: Selling structured behavioral evaluation datasets to AI labs, researchers, and enterprise AI buyers
- **Custom evaluation environments**: Building proprietary multi-agent simulation environments for specific AI lab use cases on an engagement or subscription basis
- **Model evaluation-as-a-service**: Running evaluation campaigns for new model releases, providing structured reports on multi-agent behavioral characteristics
- **Consumer premium tier**: The public arena could support a premium tier for human players (ranked seasons, exclusive game modes, match history analytics)

The S26 batch suggests Olam Labs is in the earliest stages of commercialization. The arena usage numbers (224K+ Social Poker plays, 63.8K+ Warpath plays) indicate meaningful organic traction for the public product, providing a data asset and a platform to commercialize from.

---

## 8. Competitive Landscape

- **Scale AI and Surge AI**: Data labeling platforms that support human evaluation of AI outputs, but not designed for multi-agent behavioral evaluation at scale.
- **ARC (Alignment Research Center) and METR**: Non-profit organizations developing agent capability evaluations, not commercially oriented.
- **DeepMind Concordia**: Open-source multi-agent simulation framework for research use; not productized for external commercial use.
- **Elicit and other model evaluation tools**: Focus on single-model output quality, not multi-agent social dynamics.
- **Gaming AI companies**: Building AI opponents for entertainment, not evaluation infrastructure.
- **Academic labs**: Stanford Social Simulacra and similar projects are research-oriented and not building commercial evaluation products.

The competitive landscape is sparse, which is both an opportunity and a risk signal. The absence of well-funded competitors either means the market is genuinely nascent and Olam Labs is early, or it means the market is smaller or harder than it appears.

---

## 9. Expansion Path

1. **Expand the game library**: More game types cover more dimensions of social behavior (trading games for economic reasoning, negotiation games for conflict resolution, cooperative games for team alignment). Each new game type generates new behavioral metrics.
2. **Deepen enterprise evaluation offerings**: Move from public leaderboards to private, custom evaluation campaigns for specific enterprise use cases with custom behavioral benchmarks
3. **Training data flywheel**: Partner with AI labs to use multi-agent simulation environments for model training (reinforcement learning in social environments) rather than just evaluation
4. **Regulatory compliance product**: As AI regulation matures and requires systematic behavioral evaluation, position the Olam Labs evaluation stack as the compliance infrastructure for multi-agent AI deployment
5. **Domain-specific simulation environments**: Build specialized simulation environments for high-stakes verticals — financial market AI, medical multi-agent systems, autonomous negotiation agents — where behavioral evaluation is a regulatory and liability requirement

---

## 10. What Is Missing from Public Data

- **Revenue model and pricing**: No public pricing, no disclosed customers, no ARR. The company appears to be in a research-and-data-accumulation phase rather than commercial traction.
- **AI lab customer relationships**: Do any frontier AI labs (Anthropic, OpenAI, Google) use Olam Labs data or environments commercially? Are there commercial relationships or just public visibility?
- **Data quality validation**: The Social Lie Rate metric is graded by LLM judges. What is the reliability of this grading, and how has it been validated against human judgment?
- **Simulation fidelity for training**: Multi-agent simulation environments are compelling for evaluation, but using them for model training requires demonstrating that behaviors learned in simulation transfer to real-world agent deployments. This is an open research question.
- **Regulatory timeline**: The commercial case depends in part on AI regulation requiring multi-agent behavioral evaluations. The pace and specificity of regulatory requirements is highly uncertain.

---

## 11. Founder Interview Questions

1. Your public arena has 224,000 Social Poker plays and nearly 100,000 plays across other games. Who are these players, are they returning users or one-time visitors, and what does engagement look like beyond first play?

2. The Social Lie Rate metric is graded by LLM judges. How do you validate that the LLM graders are accurate, and what happens when the judge model and the evaluated model are from the same provider?

3. Have any AI labs (Anthropic, OpenAI, Google, Mistral) engaged with Olam Labs commercially — either licensing data, commissioning custom evaluations, or using the arena for model assessment? What does that pipeline look like?

4. The Tokenshire run (where Claude Sonnet 4.6 managed a famine as Governor Lumberton) is a fascinating research artifact. What did you learn from that run that changes how you design future simulation environments, and how do you systematically extract insights from long-horizon autonomous runs?

5. Multi-agent evaluation is compelling for safety research, but the commercial buyer who pays for it is either AI labs (few, well-resourced but cautious) or enterprises (many, but less sophisticated about multi-agent risks). Which buyer are you actually building toward, and what does a commercial relationship look like in practice?

6. Om, you were one of the best Valorant players in the world. How does competitive game expertise actually inform the design of evaluation environments, and are there game-design decisions you have made at Olam Labs that a pure ML researcher would not have made?

7. The CyberArena environment (attacker and defender multi-agent cybersecurity) is listed as internal-only. Why not public, and does this suggest a government or defense customer relationship?

8. Using simulation environments for model training rather than just evaluation would be the highest-value application of this infrastructure. What is your thesis on whether simulation-trained social behaviors transfer to real-world deployment, and what evidence do you have?

9. You are a two-person team building multi-agent simulation infrastructure, game experiences, model evaluation pipelines, and research publications simultaneously. What is the risk that you are spreading too thin, and what is the single most important thing to do in the next 6 months?

10. The regulatory environment for AI behavioral evaluation is uncertain — requirements could arrive in 6 months or 6 years. How do you build a viable business in the near term that does not depend on regulatory catalysts, while positioning for the regulatory upside when it arrives?
