# Investment Memo: Well Principled

**Batch:** YC S19
**Stage:** Early / Research
**Location:** St. Louis, MO
**Team Size:** 3
**Industries:** Artificial Intelligence, Hard Tech, Neurotechnology, Robotics
**Website:** https://wellprincipled.com

---

## 1. Industry Reality and Underlying Pain

The modern AI industry has consolidated almost entirely around a single paradigm: supervised learning on massive datasets using transformer-based neural networks trained via backpropagation and gradient descent. This approach has produced extraordinary results in language, vision, and code generation, but it has a structural ceiling. Systems trained this way are pattern matchers operating within the distribution of their training data. They cannot continually update their world model in real time, cannot discover goals that were not implicit in their training objective, and cannot plan genuinely novel paths to reach new objectives.

The skilled trades represent the most economically consequential domain where these limitations are most damaging. Electricians, machinists, plumbers, HVAC technicians, and nurses do not work from static playbooks. They practice skilled improvisation, where every solution is novel and the goal itself must often be discovered on arrival. This is precisely the operating regime where current AI systems break down.

The skilled trades are also in acute crisis: the U.S. faces a shortage of over 400,000 electricians and 500,000 construction workers, with demographic retirements accelerating the gap. Apprenticeship pipelines are slow and expensive. The economic cost runs into hundreds of billions of dollars annually in delayed infrastructure, maintenance backlogs, and unsafe workarounds.

---

## 2. Why This Problem Deserves a Company Now

Two forces are converging. First, the limitations of the current AI paradigm are becoming increasingly visible: large language models cannot reliably solve novel multi-step reasoning problems, they fail catastrophically outside training distribution, and they require constant human supervision for safety-critical tasks. The response of more compute, more data, and more RLHF has yielded diminishing marginal returns on generalization.

Second, neuroscience and cognitive science have produced a body of work over the last two decades that provides plausible computational accounts of how biological intelligence actually works. Friston active inference, Hawkins thousand brains theory, and predictive coding frameworks now give engineers a starting point specific enough to build from.

Well Principled is betting that the tools, the scientific substrate, and the commercial urgency exist simultaneously right now.

---

## 3. What Customers Did Before

For skilled trade automation, customers are robot manufacturers, automation vendors, or trade employers. Before a company like Well Principled:

- Industrial robotics vendors (Fanuc, ABB, Kuka) deploy fixed-program robots that execute pre-taught sequences in highly structured environments. Any deviation requires human intervention and reset.
- Computer vision startups apply deep learning to specific sub-tasks such as weld inspection and pick-and-place but cannot generalize across novel configurations.
- Apprenticeship programs absorb 3-5 years and significant capital to train one skilled trade worker, with high dropout rates.
- Companies simply accept the skilled labor gap and pass cost and delay on to customers.

There is no incumbent offering that can perform the discover-the-goal, improvise-a-solution loop that defines skilled trade work.

---

## 4. Product Mechanics

Well Principled is building a new AI architecture informed by reverse-engineering the biological brain. The company has publicly described four core capabilities:

1. **Continual learning of a causal world model** - the system builds and updates a model of cause-and-effect relationships from ongoing experience rather than relying on a frozen pretraining model.
2. **Goal discovery and goal-directed learning** - the system identifies what outcome to pursue rather than merely optimizing toward a pre-specified reward signal.
3. **Novel planning** - the system constructs sequences of actions to reach goals it has never specifically been trained to reach.
4. **Creative knowledge generation** - the system produces genuinely new knowledge rather than recombining patterns from training data.

Their historical product footprint spans supply chain optimization, a science platform, and BODYSIM for metabolic modeling. The current tagline of neural engine for autonomous robots represents the current commercialization vehicle.

---

## 5. Key Wedge and Differentiation

The core differentiation claim is architectural: Well Principled is not fine-tuning transformers or adding retrieval-augmented generation layers. They are constructing a fundamentally different computational substrate by triangulating neuroscience, cognitive science, and evolutionary biology.

If true, this is a genuine moat. Not because neuroscience-inspired AI is new as an idea, but because the specific synthesis of continual learning plus goal discovery plus novel planning in a single deployable architecture would be unprecedented commercially.

The wedge market of skilled trades robotics is well-chosen: large enough to matter, with zero effective AI solution today, not monopolized by incumbents, and providing near-infinite novel scenarios to train and validate the generalization claims.

---

## 6. Customer Profile

Primary customers if the technology matures:
- **Robotics OEMs** seeking a neural control layer for next-generation autonomous systems (Agility Robotics, Boston Dynamics, Figure AI)
- **Trade labor employers** with large field workforces in electrical, HVAC, plumbing, and construction
- **Defense and government** - DoD has explicit interest in autonomous systems operating in unstructured environments
- **Healthcare systems** - nursing and clinical support automation

Early technology validation customers may be research labs, government grants (DARPA, NIH), or strategic pilots with robotics OEMs.

---

## 7. Business Model and Pricing

Not publicly disclosed. Likely pathways:

- **Licensing** the neural architecture to robotics OEMs as a software control layer
- **Platform-as-a-service** for robotics developers building applications on the architecture
- **Government and defense contracts** during the research-to-deployment phase
- **Royalties** on deployed units in production environments

Given the team size of 3 people and the research nature of the work, the company is almost certainly pre-revenue or in early grant and contract revenue. The long timeline to commercial deployment is the fundamental business model risk.

---

## 8. Competitive Landscape

- **Numenta** - the longest-running neuroscience-AI company, focused on hierarchical temporal memory. Has not produced a commercially deployed autonomous system after two decades. A cautionary tale.
- **Vicarious** (acquired) - built a recursive cortical network inspired by biological vision. Acquired before commercial deployment.
- **Sanctuary AI** - building general-purpose humanoid robots using a cognitive architecture called Phoenix, layered on top of deep learning.
- **Figure AI, Agility Robotics, 1X** - building humanoid robots using conventional deep learning and imitation learning. Could become customers or bypass the architecture entirely.
- **DeepMind** - published extensively on neuroscience-inspired AI but focused on games and simulation, not deployed industrial robotics.

The risk is not that competitors are doing the same thing. The risk is that conventional deep learning continues to improve and renders the brain-inspired approach commercially unnecessary before it reaches maturity.

---

## 9. Expansion Path

1. **Phase 1:** Prove the architecture in a constrained skilled trade task with a robotics OEM partner
2. **Phase 2:** Generalize across trade verticals (HVAC, plumbing, construction) using the same underlying architecture
3. **Phase 3:** License the architecture as a general neural engine to any robotics platform requiring real-world generalization
4. **Phase 4:** Expand into non-robotics domains where continual learning and goal discovery are the key bottleneck (clinical decision support, scientific discovery, autonomous vehicles in unstructured environments)

The long-term bet is that if the architecture works, it becomes the foundational AI layer for any system that must operate in the real, unstructured world.

---

## 10. What Is Missing from Public Data

- No technical publications or patents publicly surfaced that validate the architectural claims. It is unclear whether the continual learning and goal discovery system has been demonstrated on any benchmark.
- No disclosed customers or partnerships with robotics OEMs. The product history spanning supply chain, BODYSIM, and a science platform suggests pivots rather than a coherent go-to-market.
- No disclosed funding details beyond YC S19 participation. A three-person team seven years after founding with no disclosed funding round raises questions about capital efficiency vs. capital starvation.
- The about page lists multiple product areas (AI for Business, AI for Science, AI for Health) with no clear indication of current focus.
- No disclosed neuroscience or cognitive science co-founder despite the core thesis being a neuroscience-inspired architecture.

---

## 11. Founder Interview Questions

1. You claim that backprop, gradient descent, and transformers are structurally incapable of continual learning and goal discovery, but systems like DreamerV3 and other model-based RL approaches partially address these. Where specifically do those approaches fail, and how does your architecture succeed where they do not?

2. The company has been operating for seven years with a very small team. What have you concretely built and validated? Can you describe a specific task or benchmark where your architecture outperforms the state of the art?

3. Your product history includes supply chain optimization, BODYSIM, and a science platform. What is the current product focus, and how do those earlier products relate to the neural engine you are now building?

4. The most successful neuroscience-inspired AI company to date (Numenta) has not produced a commercially deployed autonomous system after 20 years. What is your specific plan to avoid that outcome?

5. Who are your current customers or pilots, and what revenue or meaningful non-dilutive funding (grants, contracts) have you generated to date?

6. What is the scientific evidence base for your specific claims about the brain algorithms for continual learning and goal discovery? Are these computationally formalized and implemented, or still at the conceptual level?

7. The skilled trades are your stated wedge market. What specific trade task are you targeting first, what robot hardware will you deploy on, and what does a successful pilot look like in concrete measurable terms?

8. How do you intend to compete with well-funded humanoid robotics companies (Figure, Agility, 1X) that are deploying in trade-adjacent environments right now using conventional deep learning and winning commercial contracts?

9. You have three people on the team. What is the current team composition, and who brings the neuroscience and cognitive science expertise to validate your biological grounding claims?

10. What would it take to make this company venture-scale on a 7-10 year horizon? If the architecture works, what does the business look like, and if the architecture takes 15 years, what is the capital plan to get there?
