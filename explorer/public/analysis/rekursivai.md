# rekursiv.ai -- Investment Memo

**Batch:** S26 | **Status:** Active | **Team:** 2 | **Location:** San Francisco, CA
**Founders:** Joshua V. Dillon (Co-Founder), Dan Kondratyuk (Co-Founder)
**Website:** https://rekursiv.ai
**Industries:** Artificial Intelligence, Deep Learning, Machine Learning

---

## 1. Industry Reality and Underlying Pain

ML research is the world's most capital-intensive knowledge-production process. A single breakthrough -- a new architecture, a new training technique, a new inference optimization -- can shift the competitive landscape of AI by orders of magnitude. Yet the production of these breakthroughs depends almost entirely on human researchers: PhD-trained scientists who generate hypotheses, design experiments, interpret results, and synthesize findings. The bottleneck is not compute, data, or funding. It is the number of high-quality researchers who can do genuine scientific discovery.

The current AI scaling era has produced enormous returns from throwing more compute at larger models trained on more data. But the marginal return on pure compute scaling is diminishing. The next order-of-magnitude improvements in AI capability are more likely to come from algorithmic innovation -- better architectures, better training recipes, better inference strategies -- than from another 10x in compute. Algorithmic improvements compound differently: a better training recipe that reduces compute cost by 10x benefits every subsequent model trained.

The rate-limiting factor is the number of skilled researchers who can run rapid experiment cycles, interpret surprising results, and generate novel hypotheses. A top-tier AI research lab can sustain perhaps 50-200 productive research scientists. Scaling that to thousands or millions of researchers doing parallel discovery is physically impossible with human scientists. It is, however, potentially achievable with AI scientists.

## 2. Why This Problem Deserves a Company Now

Three preconditions have now been met. First, frontier LLMs are competent coders. They can implement a specified experimental design in Python, run it, parse the output, and report results without human hand-holding -- this is the foundation layer that makes automated experimentation tractable. Second, LLMs are showing genuine capability at generating plausible scientific hypotheses, synthesizing experimental results in ways that surface non-obvious patterns. The rekursiv.ai blog demonstrates this with the Sudoku experiment: the AI Analyst identified the halt-first ensemble property -- that the fastest-converging model in a parallel set is the most accurate -- an insight with biological analogues in cortical winner-take-all circuits that the human founder states he would not have independently generated. Third, there are now measurable, falsifiable benchmarks for autonomous AI research success: rekursiv.ai has demonstrated 97% Sudoku accuracy versus 85% prior state of the art, at 167x lower compute cost, using an algorithm the founders describe as genuinely non-obvious to trained human researchers.
## 3. What Customers Did Before

The customers for this product are AI research teams -- at AI labs, technology companies, pharmaceutical companies, material science firms, and any organization that funds ML research. Before autonomous research systems existed, these teams relied entirely on human research scientists (expensive at $300K-$800K total compensation for senior ML researchers at top labs, slow at months per experiment cycle, and limited in parallel hypothesis exploration). Hyperparameter search tools (Optuna, Ray Tune, Weights & Biases Sweeps) automate parameter search within a fixed experimental design but do not generate novel hypotheses or change the experiment architecture. AutoML platforms (Google AutoML, Azure AutoML, H2O.ai) automate model selection and feature engineering for applied ML tasks but operate in a narrow band of standard architectures -- not useful for research-frontier problems. Internal experiment management systems built by labs still require humans to interpret results and design the next experiment. No existing tool closes the hypothesis generation and experimental design loop autonomously.

## 4. Product Mechanics

rekursiv.ai's product is described as "a cockpit for autonomous research." The workflow: (1) A research team defines a problem and a success metric (a benchmark, a performance target, a cost constraint). (2) rekursiv.ai dispatches a fleet of AI Scientists -- autonomous agents organized into distinct roles: Scientist (hypothesis formation, research strategy), Analyst (result interpretation, pattern identification), Engineer (implementation, no freelancing), and Reviewer (validation, leaderboard management). (3) The AI Scientists run experiment cycles: form hypothesis, design experiment, implement, execute on GPU, analyze results, update understanding, form next hypothesis. (4) Every claim is traced to evidence, maintaining a research log linking every conclusion to the experiments that produced it. (5) A human researcher can join as a "fellow Scientist" to redirect experiments or inject domain knowledge -- or the system runs fully unattended.

The key architectural insight is role specialization. A single general-purpose agent degrades into conflicting objectives. Separating the Scientist (strategy) from the Engineer (implementation) from the Analyst (interpretation) and the Reviewer (validation) creates productive tension and clean accountability boundaries analogous to how a well-run human research team operates. The demonstrated output: 984 experiments in 30 days at approximately $500 in compute, yielding a novel algorithm with 167x better cost efficiency and 12 percentage point accuracy improvement over prior state of the art.
## 5. Key Wedge and Differentiation

The wedge is an extraordinary founding team with direct credibility in exactly the research domain they are automating. Joshua Dillon created TensorFlow Probability (1M+ monthly downloads), built the first prototype of Veo (Google's video generation model), contributed to Gemini and VideoPoet (ICML 2024 Best Paper), and has 11,600+ research citations from 14 years at Google, DeepMind, and Luma AI. Dan Kondratyuk is the first author of VideoPoet (ICML 2024 Best Paper), led World Models at Luma AI, and built large-scale multimodal models for image, video, audio, and text. This is not a team building AI research tools from the outside -- these are the people who would use the tools themselves.

The differentiation from existing tools is fundamental: rekursiv.ai is the only company targeting the hypothesis generation and experimental design layer of ML research. Every other tool (AutoML, hyperparameter search, experiment tracking) assumes the researcher has already defined the experiment. rekursiv.ai builds the system that defines the experiments. The ARC-AGI results and Sudoku results are early external validations on well-defined, publicly benchmarked problems where it is easy to verify whether the system genuinely discovered something new.

## 6. Customer Profile

**Near-term primary customer:** AI research teams at technology companies (Google, Meta, Microsoft, Apple, Nvidia, OpenAI, Anthropic, Mistral, Cohere) that run continuous ML research programs and need to accelerate experiment throughput. These teams spend tens of millions on research infrastructure and human researcher compensation. A system that can run 10x more experiment cycles per dollar is transformatively valuable. **Near-term secondary customer:** Applied ML teams at pharmaceutical companies, materials science firms, and industrial research organizations where ML is increasingly the core research methodology and the talent pool of ML researchers is severely constrained. **Medium-term:** Academic ML research labs that cannot afford the headcount to compete with industry labs on experiment throughput. A tool that lets a 5-person academic group run experiments at the scale of a 50-person industry team changes the competitive dynamics of academic research. Current access model: by email only (contact@rekursiv.ai), consistent with an early-access, research-partnership model rather than self-serve SaaS.

## 7. Business Model and Pricing

No public pricing is available, consistent with an early-stage company building relationships with initial research partners. The likely commercial model evolves in stages. Phase 1 (current): research partnerships -- deploy the system with 3-5 AI research teams, refine the product, generate case studies and benchmarks. Phase 2: annual subscriptions or usage-based pricing per research problem deployed. A research team running the system for one month spent approximately $500 in compute in the Sudoku example. At a 10-20x margin on compute, a $5K-$10K per month subscription per research team is plausible for the early product. Phase 3: enterprise research contracts with large AI labs or pharmaceutical companies -- a large language model pre-training project, a drug discovery campaign, or a materials discovery program could justify $1M-$10M+ in annual contract value if the system demonstrably accelerates research output. The underlying economics are strong: the system's value is in compute leverage and researcher hours saved, both measurable.
## 8. Competitive Landscape

This is an emerging category with no established leader. **Sakana AI:** Japanese AI lab founded by former Google Brain researchers, building AI Darwin systems for automated scientific discovery. Well-funded and the most direct strategic competitor. **FutureHouse:** AI for scientific research, funded by Eric Schmidt. Focused on biology and life sciences. **The AI Scientist (Sakana, 2024):** Open-source paper demonstrating ML-generated research papers -- proof of concept rather than a product. **OpenAI and Anthropic internal research automation:** Large labs are investing in automating portions of their own research workflows. Could build something similar internally, but the coordination and role specialization architecture rekursiv.ai has developed is non-trivial. **DeepMind AlphaFold, AlphaTensor, AlphaCode 2:** DeepMind has demonstrated domain-specific AI science systems for specific problem types (protein folding, matrix multiplication optimization). Not general-purpose research automation. **Weights & Biases, MLflow, Comet:** Experiment tracking tools that capture results but do not generate hypotheses.

rekursiv.ai's advantage over Sakana and FutureHouse is the founders' direct credibility in ML research and demonstrated results on ML-specific benchmarks. ML research teams are more likely to trust a system built by recognized ML researchers. The key competitive risk: a large lab builds this internally and does not offer it externally.

## 9. Expansion Path

**Research domain expansion:** Current demonstrations are in ML research (model training, architecture search, algorithm design). Next domain expansions could be biology and genomics (AI scientists designing wet lab experiments), chemistry and drug discovery (molecular design problems have the hypothesis-experiment-result structure the system is designed for), and physics simulations (materials science and semiconductor design). **Scale:** The founders frame the long-term vision as millions of AI scientists running billions of experiments. At this scale, discoveries generated become a training source for the next generation of foundation models -- a potentially civilization-scale vision that is also a potentially very large commercial opportunity. **Platform:** A marketplace or API for research problem definitions, evaluation benchmarks, and discovered algorithms could create network effects. Research teams submit problems; AI scientists discover solutions; successful algorithms become part of a shared knowledge base. **From automation to autonomy:** Future iterations could autonomously identify high-value research problems based on the literature and competitive landscape -- genuine AI-initiated research.
## 10. What Is Missing from Public Data

- Pricing and commercial model for initial customers
- Number of research teams currently using the system
- Results outside the ML domain: has the system been tested on other scientific problem types?
- Compute cost structure: the $500 Sudoku example uses a single RTX 5090; what is the cost at scale for frontier model research problems?
- IP ownership model: who owns the algorithms and discoveries made by the AI scientists -- the customer or rekursiv.ai?
- Total funding raised beyond YC
- Team expansion plans: at 2 people, there are severe capacity constraints on product development, customer support, and research validation
- Comparison results against other AI research automation approaches (Sakana AI, FutureHouse)
- Details of the ARC-AGI work: the company claims 10,000x cost reduction while maintaining state-of-the-art accuracy -- this needs quantification

## 11. Founder Interview Questions

1. The Sudoku result is compelling -- 167x cheaper and 12 points more accurate. What is the next problem you have run the system on, and what were the results? You need more than one demonstration to establish that this is a general capability.

2. The system currently requires a human-defined problem and benchmark -- where does autonomous problem selection appear on your roadmap, and what does that require technically?

3. IP ownership is a critical enterprise question: when an AI scientist at rekursiv.ai discovers a novel algorithm for a paying customer's research problem, who owns the patent rights, and how does this vary by contract structure?

4. You are 2 people building a system intended to run millions of AI scientists. What is the minimum team size to achieve the commercial version of this product, and what does your hiring plan look like for the next 12 months?

5. Sakana AI has well-funded backing and a similar thesis on AI-generated research. Where have you seen the most meaningful technical differentiation, and what does your approach get right that theirs misses?

6. The founders' credibility in ML research is central to the pitch. How do you translate that into customer trust at organizations where you do not have existing relationships, and what does your sales motion look like for the first 10 customers?

7. The "cockpit for autonomous research" framing implies a human researcher interacting with the system. How much of the value requires an expert human to interpret results and guide strategy versus the system running fully unattended?

8. ARC-AGI costs reduced by 10,000x while maintaining accuracy is a strong claim -- what exactly was the prior cost baseline, what did you achieve, and can you point to a public benchmark result that validates this?

9. Foundation model providers (Anthropic, OpenAI, Google) could build this capability internally and either use it themselves or release it. How do you think about the risk that your most likely customers become your competitors?

10. The long-term vision -- AI scientists whose discoveries train the next generation of AI models -- implies a recursive self-improvement dynamic. What are the safety guardrails in your current architecture, and how does your thinking about AI safety inform the design of systems that autonomously generate new AI capabilities?