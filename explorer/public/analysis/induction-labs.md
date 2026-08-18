# Induction Labs — Investment Memo

**Batch:** YC S26 | **Stage:** Research / Pre-product | **Team:** 2 | **Location:** San Francisco
**Tagline:** Building intellectually curious AI
**Website:** https://inductionlabs.com | **Group Partner:** Harj Taggar

---

## 1. Industry Reality and Underlying Pain

The current generation of frontier AI models — GPT-5, Gemini 2.5, Claude 4 — share a fundamental architectural assumption: learning happens at training time, not at inference time. Once trained, models are static. They cannot update their weights from new experiences, cannot grow their knowledge through interaction with the world, and cannot discover anything genuinely novel beyond what was in their training data. This is a deep limitation. The hallmark of human intelligence is not the accumulation of a fixed knowledge base — it is the capacity to encounter the world, notice contradictions and surprises, and update understanding accordingly. Curiosity is not a personality trait; it is the engine of intelligence itself. Current AI systems, despite impressive capabilities, do not have this engine. They are extraordinarily sophisticated pattern-matching systems trained on humanity's recorded knowledge, but they cannot generate genuinely new knowledge through autonomous exploration. The pain this creates is subtle but profound: AI agents that cannot learn from their own experience plateau, require constant human curation of training data, and cannot scale intelligence beyond what humans have already articulated in text.

---

## 2. Why This Problem Deserves a Company Now

Induction Labs' founding premise is that the next phase of AI capability will not come from scaling language model pretraining further but from a new paradigm: learning from observation, specifically from video. The hypothesis is backed by a concrete technical result: their Photon-1 model, pretrained solely on computer use videos with no action labels, learns to complete computer tasks at a level competitive with Gemini 3.1 Flash-Lite — at 30x less compute and 3x lower inference cost. This is remarkable. It demonstrates that video observational data, properly structured, is a richer training signal than text-based instruction-following data for procedural tasks. The timing matters because the compute infrastructure to run this kind of pretraining at meaningful scale now exists, video data is abundant and underutilized in AI training, and the limitations of purely text-trained models are becoming increasingly apparent as the AI research community pushes against the capability plateau of current architectures.

---

## 3. What Customers Did Before

This is a research lab, not a product company with identifiable customer workflows to replace. The relevant comparison is to existing approaches for learning from video. The incumbent method is Inverse Dynamics Modeling (IDM): infer the actions taken in a demonstration video, then train a model to imitate those actions. IDM has a fundamental limitation — you can only learn from videos where you can successfully infer the actions. Much of what humans do on video (subtle judgment, improvisation, creative problem-solving) has no simple action representation, making it invisible to IDM-based methods. Video diffusion models can generate plausible-looking video but struggle with the complex planning and text-layout understanding required for tasks like computer use. World models (Genie, DIAMOND) learn to simulate environments but have not demonstrated strong task completion. Induction Labs' imagination model approach sidesteps the action inference problem entirely by predicting future states in representation space — learning what should happen next, not which specific motor command produces it.

---

## 4. Product Mechanics

Induction Labs has published one research result: Photon-1, their initial imagination model architecture. The system has four components. (1) A differential latent encoder that converts each video frame into 960 discrete tokens (2.2KB per frame) using finite scalar quantization (FSQ), representing semantic content and frame-to-frame differences rather than raw pixels. This encoding achieves 100x compression versus existing OCR and multimodal-model representations while preserving the text, layout, and state changes needed to understand video. (2) An imagination model: a transformer that predicts the next set of latent tokens autoregressively, essentially predicting "what should happen next" in representation space. (3) After pretraining on video with no action labels, the model is finetuned with a small number of action-labeled trajectories (fewer than 35,000 in their experiments) to produce a capable computer-use agent. (4) Online reinforcement learning via real-time rollouts on virtual machines at scale further improves performance. Critically, the learned representations transfer beyond computer use to physical simulations (billiards) and board games (checkers), suggesting the pretraining learns genuinely general dynamics.

---

## 5. Key Wedge and Differentiation

The key technical insight is that imagination models — models predicting future world states in representation space rather than pixel space — are uniquely suited to learning from observational video. This matters for three reasons: (1) Action labels are not required, which are expensive and often ill-defined. (2) The model learns causal structure (what causes what) rather than just correlation. (3) The compression approach makes large-scale video pretraining computationally tractable. If this architecture scales as expected, the implication is significant: every domain where human expertise is captured on video — surgery, manufacturing, scientific experiments, skilled trades — becomes a potential training domain for AI agents without requiring expensive human annotation. The company name signals the philosophical bet: "induction" in the epistemological sense — learning generalizable rules from specific observed instances. The July 2026 Photon-1 publication provides a concrete empirical anchor for the research program and demonstrates that the team can execute, not just theorize.

---

## 6. Customer Profile

Induction Labs is not currently selling a product; they are building fundamental research with near-term commercial implications. The potential customer landscape: (1) Enterprise AI teams seeking capable computer-use agents at lower cost than current LLMs. (2) Robotics companies needing embodied agents trained from video observation rather than expensive physical demonstration. (3) Government and defense agencies requiring agents that can learn in-domain from classified video data without relying on public model APIs. (4) Industrial automation companies that want to teach robots new tasks through video demonstration. (5) The research community, which will use and build on imagination model architectures. The most immediate commercial application is computer use — autonomous agents that operate software interfaces — which is a large and rapidly growing market as enterprises automate knowledge worker tasks.

---

## 7. Business Model and Pricing

Not yet established. A research lab at YC S26 with a team of 2 is almost certainly pre-revenue. The likely paths to commercialization are: (1) API access to Photon-1 or successor models, priced per inference, competing on cost efficiency (claimed 3x cheaper than Gemini Flash-Lite per task). (2) Enterprise licensing of fine-tuned imagination models for specific domains (surgical training data, manufacturing video). (3) Foundation model company with direct compute/API revenue, similar to Anthropic, Mistral, or Cohere. (4) Acquisition by a large AI lab or robotics company seeking the underlying architecture and team. The YC backing and Harj Taggar as group partner suggest the company is positioned as a potential frontier model company, not a vertical application.

---

## 8. Competitive Landscape

The imagination model research space is nascent but the broader video-pretraining and world model space is crowded with well-capitalized players. Research-level competitors: DeepMind (Genie, video world models), Google Brain (video diffusion research), OpenAI (GPT-4o video understanding and upcoming agentic work), Meta AI (video generation research). Startup competitors: World Labs (spatial intelligence, Fei-Fei Li, $230M raised), Physical Intelligence (robot learning from human video, $400M raised), Wayve (video-trained autonomous driving). The key claim is efficiency: Photon-1 matches Gemini Flash-Lite on computer use benchmarks while using 30x less compute and costing 3x less to run. If this holds and scales, it is a meaningful advantage — better compute efficiency means faster iteration cycles and a lower cost basis for deployment. The risk is that frontier labs replicate the architecture at their scale, negating the startup advantage. The defense must be speed of research iteration and a proprietary dataset of diverse video pretraining.

---

## 9. Expansion Path

Phase 1: Publish the imagination model research, establish scientific credibility, and attract research talent. The July 2026 Photon-1 blog post is the opening move. Phase 2: Scale Photon-1 pretraining to broader video domains — physical dynamics (manufacturing, robotics), skilled labor (medical procedures, craft work), and social interaction. Each new domain is a potential vertical product. Phase 3: Build a computer-use AI product on top of the foundation model, competing with Anthropic computer use, OpenAI Operator, and emerging autonomous agent platforms. Phase 4: License the imagination model architecture to robotics companies, embodied AI labs, or industrial automation customers for domain-specific deployment. The long-term prize is the same as every frontier AI lab: if imagination models are the path to autonomous learning, the first company to crack this at scale owns the most valuable technology trajectory in history.

---

## 10. What Is Missing from Public Data

Key unknowns: (1) Founder research backgrounds — Jonathan Li and David Li have minimal public information. Their PhD programs, research labs, and advisors are critical to assessing whether this team can execute a research agenda competing with world-class AI labs. (2) Scale of Photon-1 — the model parameter count and pretraining compute budget are not disclosed, making it impossible to assess where this sits relative to frontier models. (3) Benchmark methodology — the internal benchmark where Photon-1 surpasses Gemini 3.1 Flash-Lite is not a public benchmark, limiting external validation. (4) Funding beyond YC — a team of 2 building foundation models needs significant GPU compute; their funding source for this compute is unclear. (5) Research roadmap — which domains and capabilities are on the near-term agenda, and what is the path from Photon-1 to a deployed product? (6) Relationship with Harj Taggar — Taggar is a former YC partner who has backed many infrastructure companies; his specific conviction about this team would be informative.

---

## 11. Founder Interview Questions

1. Walk me through your academic and research backgrounds — where did you develop the imagination model hypothesis, and who are your intellectual mentors in this research area?
2. The Photon-1 benchmark comparison is against Gemini 3.1 Flash-Lite on an internal benchmark — what is the task distribution in that benchmark, and how confident are you it generalizes to real-world computer use tasks?
3. You claim 30x less compute and 3x cheaper inference than Gemini Flash-Lite. Can you walk through the exact compute accounting — pretraining FLOPS, inference FLOPS, and how you are making this comparison apples-to-apples?
4. The generalization to checkers and billiards from computer-use pretraining is genuinely surprising — what is your mechanistic explanation for why the representations transfer, and what are the limits of that transfer?
5. DeepMind, Google, Meta, and OpenAI all have large video pretraining research programs. What specifically have they missed that you have found, and why haven't they found it?
6. Physical Intelligence has raised $400M to learn robot policies from video. How does your approach compare to theirs, and is physical robotics on your roadmap?
7. You are two people building what amounts to foundational AI research. What is your compute budget, where does it come from, and what is your plan for scaling the team?
8. The manifesto describes AI that "discovers past us" — what does that mean concretely in the next 2 years, not as a philosophical statement but as a technical milestone?
9. What happens to your approach if OpenAI or Anthropic simply trains their next model on a large corpus of video data using a similar next-latent-token-prediction objective — does your advantage evaporate?
10. What is the commercial milestone you are building toward in the next 12 months — a published research paper, an API product, a partnership with a robotics company, or something else?
