# Learning 100% Sudoku Accuracy, rekursiv.ai

**URL:** https://rekursiv.ai/blog/100-percent-accuracy-on-sudoku/
**Description:** Our AI team discovered a method to achieve 100% accuracy on Sudoku from data alone. We will continue to Apache 2.0 license the discoveries and some of the underlying system components, having started with configgle and sagent.

---

## Learning 100% Sudoku Accuracy with a Neural Network

Our AI team discovered a method to achieve 100% accuracy on Sudoku from data alone. We will continue to Apache 2.0 license the discoveries and some of the underlying system components, having started with configgle and sagent.

Dan Kondratyuk & Joshua V. Dillon

### Why Sudoku?

We used Sudoku as a platform because it’s quick and small, but still surprisingly hard for ML. The quick iteration time of experiments allowed us to rapidly calibrate and improve the AI system over several generations, testing hundreds hypotheses in parallel in a matter of days.

Below we provide more details on how we got here, the discoveries the AI team made, and where we are headed next.

### 100% accuracy on Sudoku with a transformer

Sudoku is easily solved with inductive methods such as iterative deepening, which exhaustively searches the problem’s decision space. Yet models trained from data have difficulty learning the rules of Sudoku.

We started from Tiny Recursive Models (TRM), which reported 87.4% accuracy using an MLP-Mixer with a 7M model and 36 hours of training on an L40. We set an explicit goal of achieving 100% accuracy in 1 hour, then unleashed our AI scientists. The system launched multiple parallel research arms that saturated our cluster within minutes.

Sudoku accuracy across experiments
0
20
40
60
80
100
110
Time
Accuracy (%)
TRM 87.4%

Figure 1. Each point represents a completed Sudoku experiment. The red roofline traces the running-best single-model accuracy. Red diamonds mark inference-time improvements on previous checkpoints, while gray points are non-roofline measured runs. Crosses indicate failures.

In total, the AI team launched 684 experiments over 4 days, resulting in approx. 125,000 lines of code or about 180 lines per experiment. To ensure faster progress, each experiment was capped at 1 hour of training.

We additionally required the team use a transformer architecture rather than MLP-Mixer under the belief this would generalize better, despite the fact that initially the transformer reached 36% accuracy while MLP-Mixer reached 87% under the same training settings.

#### Sudoku accuracy across experiments

#### Hypothesis-Pinning Search (HPS)

Below is a visualization of the HPS algorithm in action. One early finding in the team’s analysis of board states was that the q-head which tells the model when to halt can be used as a perfect validator when paired with test-time augmentation (TTA). That is, the learned halt head for Adaptive Computation Time (ACT) classifies any board state as solved or unsolved with 100% accuracy. The team exploited this fact to increase the number of ACT iterations until the model found a correct solution. Below we visualize one particularly challenging example solved with this algorithm.

Visualization of the Sudoku Solver
9
8
7
6
4
9
6
4
8
7
9
6
8
7
2
1
4
3
3
4
8
3
6
9
7
8
4
q-head logit
accept at q ≥ 7.875
constraint violations
conflicting digits
zero
pin entropy
selected-digit probability
cell confidence
digit changed
pinned hypothesis
×
conflicting digit
Trace state (click to drag)
Speed
0.25×
1×
4×
Pause

Step 1/560 · rollout 1/64 · ACT 1/32 · q = -5.81 · sigmoid 0.30% · root rollout

root rollout. ACT 1 of 32. q logit -5.81. Sigmoid confidence 0.30 percent.

Figure 2. One difficult example solved by our model using Hypothesis-Pinning Search over multiple inference steps. The search tree traces rollouts through pinned hypotheses. The red q-head curve gives the halting logit used to determine when the search should stop.

At step 227 above, the model found a near-solution with only 3 conflicting digits, which caused a spike in the q-head logit. However, it was not enough to reach the threshold, so the search continued until it found the correct answer. We see a latching effect where the model no longer changed its answer once it was very confident that it had reached the solution.

We can also visualize how often the model needs to go beyond its configured budget of 32 ACT steps. In 95% of puzzles, the model halted early.

Inference Steps by Puzzle
1
2
4
8
16
32
64
128
256
512
1.0k
2.0k
4.1k
8.2k
16k
33k
51k
0%
10%
20%
30%
40%
50%
60%
70%
80%
90%
100%
32-step ACT budget
puzzles, hardest → easiest (% of total)
Total ACT steps (log scale)

#### Visualization of the Sudoku Solver

#### Inference Steps by Puzzle

### Limitations

The 100% result is specific to Sudoku-Extreme and the related 99,768-puzzle stress test described above. It does not imply that HPS transfers unchanged to other domains. In our ARC-AGI experiments, for example, literal branching HPS did not improve accuracy, although its feedback-and-repair mechanism did.

### What’s next

Broadly speaking our primary objectives are to:

Understand and overcome the limits of autonomous science.
Produce useful artifacts for the community.

In the coming weeks, our primary focus is to expand our system across harder and more varied challenges.

If you feel inspired to help, email hiring@rekursiv.ai.

If you’d just love to chat, drop us a line at contact@rekursiv.ai.

As we release more of our system we’ll also be setting up a platform for realtime discussion and sharing of results. Our goal is to accelerate knowledge discovery and that starts with building a community of scientists, engineers, and hackers (both human and AI).

### Citation

@misc{rekursivai2026pushingsudoku,
  author = {Kondratyuk, Dan and Dillon, Joshua V.},
  title = {Pushing the Limits of Autonomous {ML} Science: Sudoku},
  year = {2026},
  month = jul,
  publisher = {rekursiv.ai},
  url = {https://rekursiv.ai/blog/100-percent-accuracy-on-sudoku/}
}

### References

Adaptive Computation Time for Recurrent Neural Networks, arXiv:1603.08983.
Generative Recursive Reasoning, arXiv:2605.19376.
Lattice Deduction Transformers, arXiv:2605.08605.
Less is More: Recursive Reasoning with Tiny Networks, arXiv:2510.04871.
MAGVIT: Masked Generative Video Transformer, arXiv:2212.05199.
Muon: An optimizer for hidden layers in neural networks, technical note.
Probabilistic Tiny Recursive Model, arXiv:2605.19943.
Query-Key Normalization for Transformers, arXiv:2010.04245.
Speed is Confidence, arXiv:2601.19085.
Structured Denoising Diffusion Models in Discrete State-Spaces, arXiv:2107.03006.

### Appendix: selected benchmark results

These tables compare the main small recursive-model results and the most relevant visual or test-time-training systems discussed above.

#### Sudoku-Extreme

METHOD	PARAMS	ACCURACY
Ours (HPS)	7M	100.0%
LDT	0.8M	99.96%
PTRM	7M	98.8%
SIC	7M	97.2%
GRAM	10.9M	97.0%
TRM	7M	87.4%

Accuracy is whole-grid exact accuracy on Sudoku-Extreme. LDT’s row uses the authors’ corrected full-evaluation estimate rather than the original 100% claim.

Specifically the Sudoku-Extreme benchmark. 
↩

Lattice Deduction Transformers originally reported 100% on Sudoku-Extreme, but the authors later corrected it to 99.96%. 
↩

We evaluated on AI Escargot, Inkala 2010, Arto Inkala’s 2012 puzzle, Golden Nugget, MagicTour Top 1,465, forum-hardest, Sudoku Explainer 11+, and Royle 17-clue catalogs, achieving 100% on all 99,768 puzzles. 
↩

Join us →
Return to the blog
