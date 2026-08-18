# Pushing the Limits of Autonomous ML Science, rekursiv.ai

**URL:** https://rekursiv.ai/blog/pushing-limits-arc-agi/
**Description:** We're excited to share Pareto record-setting ARC-AGI results invented by an autonomous team of AI scientists. This team achieved 71.4-75.5% on ARC-AGI-1 and 17.5% on ARC-AGI-2 at 16× to 11,600× lower computational cost than LLMs with similar accuracy. We will continue to Apache 2.0 license the discoveries and some of the underlying system components, having started with configgle and sagent.

---

## Pushing the Limits of Autonomous ML Science on ARC-AGI

We're excited to share Pareto record-setting ARC-AGI results invented by an autonomous team of AI scientists. This team achieved 71.4-75.5% on ARC-AGI-1 and 17.5% on ARC-AGI-2 at 16× to 11,600× lower computational cost than LLMs with similar accuracy. We will continue to Apache 2.0 license the discoveries and some of the underlying system components, having started with configgle and sagent.

Dan Kondratyuk & Joshua V. Dillon

#### ARC-AGI-1 (Public Eval)

### Why ARC-AGI?

We focused on ARC-AGI because this problem represents a fundamental shortcoming in modern ML systems.

Modern ML systems are usually transductive learners who, unlike humans (inductive learners), don’t explicitly learn general rules and instead use examples to guess answers. Introduced in On the Measure of Intelligence, ARC-AGI is a benchmark of skill acquisition and generalization under constrained prior knowledge. Its defining property is that the puzzles are easy for humans yet remain hard for ML.

### Accurate tiny models on ARC-AGI

We kickstarted our AI scientist team with a 44.9% control on ARC-AGI-1 based on the transformer variant of Tiny Recursive Models (TRM) (published as 44.6%). By hill-climbing on its own hypotheses, their single model version peaked at 71.4% test-set accuracy and the ensemble variant hit 75.5% for max delta of 30.6%. This treatment also transferred to ARC-AGI-2, improving from TRM’s 7.8% result to 17.5%.

But what’s more exciting is how they achieved these results. Fig. 2 shows the AI team’s extended campaign on the ARC-AGI-1 benchmark.

ARC-AGI-1 accuracy across experiments
0
20
40
60
80
Time
Accuracy (%)
TRM 44.6%

Figure 2. Each point is a completed full evaluation. The red roofline traces the running-best single-model accuracy. Red diamonds mark ensemble results, while gray circles are non-roofline measured runs. Crosses indicate failures.

Across 235 experiments, the team explored 15 major research directions. Seven directions produced a durable gain in accuracy, training speed, or both, while eight produced no significant improvement. Each experiment lasted up to 48 hours, with poor-performing experiments cut short by monitoring agents.

Unlike comparable methods, our result did not use test-time training (TTT). Avoiding this additional inference cost made our method highly efficient while it outperformed many prior methods that did rely on TTT.

#### ARC-AGI-1 accuracy across experiments

#### What moved the score

The final gains came from a sequence of research campaigns. Below we rank some of their major improvements and unsuccessful approaches.

What moved ARC-AGI-1 accuracy
Muon + SwiGLU norm
+13.3
Single-state + conv FFN
+8.1
Ensemble
+4.1
Spatial augmentation + TTA
+2.5
Muon LR tuning
+1.4
Feedback corruption
+1.3
Test-time noise voting
no lift
Ranked verifier
-2.0
2D architecture
-2.1
Grid-score reranker
-15.0
Test-time training (TTT)
-20.0
RE-ARC training data
-24.0
-30
-20
-10
0
10
Change in accuracy (percentage points)

Figure 3. The chart traces the additive 30.6-point ladder from our 44.9% starting point to the 75.5% ensemble result, alongside several ideas that did not work.

When we first applied our research system to this problem, accuracy peaked at 23%. The AI team quickly discovered that we had a bug in our DDP logic causing gradients to be computed as though training used only a single GPU. After ruling out subtle discrepancies with the original source code, they reproduced the TRM baseline on 4 H100 GPUs at 44.9%.

Muon optimizer. The AI team’s first set of improvements came from transferring our best recipe from the companion Sudoku campaign, which used the Muon optimizer, high learning rates, and label smoothing. The feedforward gate in SwiGLU led to unstable gradients, so it was replaced with a gate-normalized SwiGLU sigmoid(gate) * RMSNorm(gate * value), using RMSNorm. This increased accuracy from 44.9% to 59.5%.

Simplified architecture and visual priors. The team searched the web for related ideas that might transfer to TRM. One key paper, VARC, treated ARC as a visual problem. The team found improvements when replacing the 1D transformer with a 2D conv-based ViT and 2D RoPE. However, after researching Universal Reasoning Model (URM), the team found, counterintuitively, that returning to a 1D depthwise conv integrated into the SwiGLU performed better. The team also fused TRM’s latent and answer states into one recurrent hidden state to improve accuracy from 59.5% to 67.6%.

#### What moved ARC-AGI-1 accuracy

#### Generation advanced further than selection

### Take-Aways

The biggest improvements came from novel training and evaluation algorithms rather than hyperparameter optimization. This supports rekursiv.ai’s central thesis that AI progress is not bounded by compute, but rather by ideas.

Accelerating automated ML research requires systems to ask bold questions and invent new approaches. Regrettably – and unsurprisingly – most proposed novel ideas did not survive experimental testing. This exposes a current limitation: the system’s feedback loop is gated by the time it takes an experiment to run. The faster we can run experiments, the more discoveries we can make. We believe developing faster experiments which elicit novel discovery is the most important challenge left for us to solve.

Our goal was not simply to maximize benchmark scores, but rather to establish a stronger baseline and test whether our AI scientist team could turn new ideas into measurable improvements. These campaigns show that the team can explore many ideas efficiently in parallel and find novel solutions to hard challenges. Much work remains to develop approaches that generalize better to ARC-AGI-2 and ARC-AGI-3.

### What’s next?

Broadly speaking our primary objectives are to:

Understand and overcome the limits of autonomous science.
Produce useful artifacts for the community.

In the coming weeks, our primary focus is to expand our system across harder and more varied challenges.

If you feel inspired to help, email hiring@rekursiv.ai.

If you’d just love to chat, drop us a line at contact@rekursiv.ai.

As we release more of our system we’ll also be setting up a platform for realtime discussion and sharing of results. Our goal is to accelerate knowledge discovery and that starts with building a community of scientists, engineers, and hackers (both human and AI).

### Citation

@misc{rekursivai2026pushingarcagi,
  author = {Kondratyuk, Dan and Dillon, Joshua V.},
  title = {Pushing the Limits of Autonomous {ML} Science: ARC-AGI},
  year = {2026},
  month = jul,
  publisher = {rekursiv.ai},
  url = {https://rekursiv.ai/blog/pushing-limits-arc-agi/}
}

### References

Addressing ARC via Procedural Example Generation, arXiv:2404.07353.
ARC Is a Vision Problem!, arXiv:2511.14761.
ARC Prize 2025: Technical Report, arXiv:2601.10904.
C-voting: Confidence-Based Test-Time Voting without Explicit Energy Functions, arXiv:2604.13521.
Generative Recursive Reasoning, arXiv:2605.19376.
GLU Variants Improve Transformer, arXiv:2002.05202.
Hierarchical Reasoning Model, arXiv:2506.21734.
Less is More: Recursive Reasoning with Tiny Networks, arXiv:2510.04871.
LoopViT: Scaling Visual ARC with Looped Transformers, arXiv:2602.02156.
Muon: An optimizer for hidden layers in neural networks, technical note.
Muon is Scalable for LLM Training, arXiv:2502.16982.
On the Measure of Intelligence, arXiv:1911.01547.
Probabilistic Tiny Recursive Model, arXiv:2605.19943.
Reasoning is a Modality, arXiv:2601.13562.
Root Mean Square Layer Normalization, arXiv:1910.07467.
Rotary Position Embedding for Vision Transformer, arXiv:2403.13298.
Simple and Scalable Predictive Uncertainty Estimation using Deep Ensembles, arXiv:1612.01474.
Slots, Transitions, Loops: Learning Composable World Models for ARC, arXiv:2606.12316.
The Surprising Effectiveness of Test-Time Training for Few-Shot Learning, arXiv:2411.07279.
Training Verifiers to Solve Math Word Problems, arXiv:2110.14168.
Universal Reasoning Model, arXiv:2512.14693.

### Appendix: selected benchmark results

This table compares the main small recursive-model results and the most relevant visual or test-time-training systems discussed above.

#### ARC-AGI-1 and ARC-AGI-2

METHOD	PARAMS	ARC-AGI-1	ARC-AGI-2	TTA	TTT
Ours (ensemble)	5 × 7M	75.5%	—	✅	❌
Ours (single model)	7M	71.4%	17.5%	✅	❌
Loop-OWM	10.6M	67.3%	22.5%	✅	✅
LoopViT Large	18M	65.8%	—	✅	✅
Reasoning is a Modality (+U-Net)	83M	62.6%	11.1%	✅	✅
VARC ensemble	18M + 55M	60.4%	—	✅	✅
URM	—	53.8%*	16.0%*	✅	❌
NVARC	Qwen3-4B + TRM	53.0%	24.0%†	✅	✅
GRAM	10.9M	52.0%	11.1%	❌	❌
TRM	7M	44.6%	7.8%	✅	❌
HRM	27M	40.3%	—	✅	❌

Scores are percentages reported by each source under its own protocol, so they are not all leaderboard-equivalent. * URM reports pass@1. Its released evaluator aggregates inverse-mapped augmented views. † NVARC’s ARC-AGI-2 score is from the private evaluation. TTA is test-time augmentation and voting, and TTT is per-task test-time training.

Join us →
Return to the blog
