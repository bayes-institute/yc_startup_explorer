# Maple-Preview Model Card — DeepGrove

**URL:** https://deepgrove.ai/maple-preview

---

#### Maple-Preview solves IMO 2024 P1 (7/7) at 281.5 tokens/s on a MacBook Pro (M5 Pro).

Only the even integers

\(\alpha=2k,\quad k\in\mathbb Z\)

The only real numbers \(\alpha\) for which \(\sum_{k=1}^{n}\lfloor k\alpha\rfloor\) is divisible by \(n\) for every positive integer \(n\) are the even integers.

Proof

Write \(\alpha=a+r\), with \(a=\lfloor\alpha\rfloor\in\mathbb Z\) and \(r=\{\alpha\}\in[0,1)\). For any \(n\),

\[ \lfloor k\alpha\rfloor=\lfloor k(a+r)\rfloor=ka+\lfloor kr\rfloor. \]

Thus

\[ \begin{aligned} S_n&=\sum_{k=1}^{n}\lfloor k\alpha\rfloor =a\sum_{k=1}^{n}k+\sum_{k=1}^{n}\lfloor kr\rfloor\\ &=\frac{an(n+1)}{2}+R_n, \end{aligned} \]

where \(R_n=\sum_{k=1}^{n}\lfloor kr\rfloor\). The condition is \(S_n\equiv0\pmod n\).

The integer contribution

Set \(T_n=an(n+1)/2\pmod n\).

If \(n\) is odd, then \((n+1)/2\) is an integer, so \(T_n\equiv0\pmod n\).
If \(n=2m\) is even, then \(n(n+1)/2=m(2m+1)\equiv m\pmod{2m}\). Hence \(T_n\equiv am\pmod{2m}\): it is \(0\) when \(a\) is even and \(n/2\) when \(a\) is odd.

Therefore the congruence splits into two cases:

Case 1: If \(a\) is even, then \(R_n\equiv0\pmod n\) for every \(n\).
Case 2: If \(a\) is odd, then \(R_n\equiv0\pmod n\) for odd \(n\), while \(R_n\equiv n/2\pmod n\) for even \(n\).
Case 1: \(a\) is even

If \(r>0\), let \(n_0=\min\{n:nr\ge1\}\). Then \(n_0\ge2\) and \(\lfloor kr\rfloor=0\) for every \(k<n_0\). Hence

\[ R_{n_0}=\lfloor n_0r\rfloor. \]

Since \((n_0-1)r<1\), we have \(n_0r<1+r<2\), so \(\lfloor n_0r\rfloor=1\). But the condition requires \(1\equiv0\pmod{n_0}\), which is impossible. Thus \(r=0\), and \(\alpha=a\) is an integer.

Now \(S_n=an(n+1)/2\). Taking \(n=2\) gives \(2\mid3a\), so \(a\) is even. Conversely, if \(a\) is even,

\[ S_n=\frac{a}{2}\,n(n+1) \]

is divisible by \(n\). Hence every \(\alpha=2k\), with \(k\in\mathbb Z\), is a solution.

Case 2: \(a\) is odd

We show that no \(r\in[0,1)\) can satisfy the required congruences.

For \(n=2\), \(R_2=\lfloor2r\rfloor\equiv1\pmod2\), hence \(\lfloor2r\rfloor=1\) and \(r\ge\tfrac12\).
For \(n=3\), \(R_3=1+\lfloor3r\rfloor\equiv0\pmod3\). Since \(\lfloor3r\rfloor\in\{1,2\}\), we must have \(\lfloor3r\rfloor=2\), so \(r\ge\tfrac23\).

Assume inductively that \(r\ge(m-1)/m\) for some \(m\ge2\). Then \(\lfloor kr\rfloor=k-1\) for every \(k\le m\). For \(n=m+1\),

\[ R_{m+1}=\frac{m(m-1)}{2}+\lfloor(m+1)r\rfloor. \]

If \(m+1\) is odd, the condition \(R_{m+1}\equiv0\pmod{m+1}\) forces \(\lfloor(m+1)r\rfloor=m\). If \(m+1\) is even, the condition \(R_{m+1}\equiv(m+1)/2\pmod{m+1}\) forces the same conclusion.

Thus \(m\le(m+1)r<m+1\), so \(r\ge m/(m+1)\). Hence \(r\ge(n-1)/n\) for every \(n\ge2\). Taking \(n\to\infty\) gives \(r\ge1\), contradicting \(r<1\).

Consequently, the only solutions are \(\alpha=2k\) with \(k\in\mathbb Z\). \(\square\)

Maple-Preview earning 7/7 on IMO 2024 Problem 1 on a MacBook Pro (M5 Pro), running at 281.5 tokens/s.

#### Only the even integers

\(\alpha=2k,\quad k\in\mathbb Z\)

##### Proof

Write \(\alpha=a+r\), with \(a=\lfloor\alpha\rfloor\in\mathbb Z\) and \(r=\{\alpha\}\in[0,1)\). For any \(n\),

\[ \lfloor k\alpha\rfloor=\lfloor k(a+r)\rfloor=ka+\lfloor kr\rfloor. \]

\[ \begin{aligned} S_n&=\sum_{k=1}^{n}\lfloor k\alpha\rfloor =a\sum_{k=1}^{n}k+\sum_{k=1}^{n}\lfloor kr\rfloor\\ &=\frac{an(n+1)}{2}+R_n, \end{aligned} \]

where \(R_n=\sum_{k=1}^{n}\lfloor kr\rfloor\). The condition is \(S_n\equiv0\pmod n\).

##### The integer contribution

Set \(T_n=an(n+1)/2\pmod n\).

If \(n\) is odd, then \((n+1)/2\) is an integer, so \(T_n\equiv0\pmod n\).
If \(n=2m\) is even, then \(n(n+1)/2=m(2m+1)\equiv m\pmod{2m}\). Hence \(T_n\equiv am\pmod{2m}\): it is \(0\) when \(a\) is even and \(n/2\) when \(a\) is odd.

Therefore the congruence splits into two cases:

Case 1: If \(a\) is even, then \(R_n\equiv0\pmod n\) for every \(n\).
Case 2: If \(a\) is odd, then \(R_n\equiv0\pmod n\) for odd \(n\), while \(R_n\equiv n/2\pmod n\) for even \(n\).

##### Case 1: \(a\) is even

If \(r>0\), let \(n_0=\min\{n:nr\ge1\}\). Then \(n_0\ge2\) and \(\lfloor kr\rfloor=0\) for every \(k<n_0\). Hence

\[ R_{n_0}=\lfloor n_0r\rfloor. \]

Since \((n_0-1)r<1\), we have \(n_0r<1+r<2\), so \(\lfloor n_0r\rfloor=1\). But the condition requires \(1\equiv0\pmod{n_0}\), which is impossible. Thus \(r=0\), and \(\alpha=a\) is an integer.

Now \(S_n=an(n+1)/2\). Taking \(n=2\) gives \(2\mid3a\), so \(a\) is even. Conversely, if \(a\) is even,

\[ S_n=\frac{a}{2}\,n(n+1) \]

is divisible by \(n\). Hence every \(\alpha=2k\), with \(k\in\mathbb Z\), is a solution.

##### Case 2: \(a\) is odd

We show that no \(r\in[0,1)\) can satisfy the required congruences.

For \(n=2\), \(R_2=\lfloor2r\rfloor\equiv1\pmod2\), hence \(\lfloor2r\rfloor=1\) and \(r\ge\tfrac12\).
For \(n=3\), \(R_3=1+\lfloor3r\rfloor\equiv0\pmod3\). Since \(\lfloor3r\rfloor\in\{1,2\}\), we must have \(\lfloor3r\rfloor=2\), so \(r\ge\tfrac23\).

Assume inductively that \(r\ge(m-1)/m\) for some \(m\ge2\). Then \(\lfloor kr\rfloor=k-1\) for every \(k\le m\). For \(n=m+1\),

\[ R_{m+1}=\frac{m(m-1)}{2}+\lfloor(m+1)r\rfloor. \]

If \(m+1\) is odd, the condition \(R_{m+1}\equiv0\pmod{m+1}\) forces \(\lfloor(m+1)r\rfloor=m\). If \(m+1\) is even, the condition \(R_{m+1}\equiv(m+1)/2\pmod{m+1}\) forces the same conclusion.

Thus \(m\le(m+1)r<m+1\), so \(r\ge m/(m+1)\). Hence \(r\ge(n-1)/n\) for every \(n\ge2\). Taking \(n\to\infty\) gives \(r\ge1\), contradicting \(r<1\).

#### Maple-Preview runs at 127 tokens/s—13× faster than 1-bit Bonsai 27B (Qwen3.6 27B) on an iPhone

MAPLE-PREVIEW
≈ 00:09
BONSAI 27B
> 05:58

Maple-Preview (127 tokens/s) vs. Bonsai 27B (9.6 tokens/s) on iPhone. Both receive the same prompt, “Make me a carrot cake.” Maple-Preview completes its response in about 10 seconds; Bonsai is still generating at the six-minute mark.

### Our Bet

We envision a shift from the age of monolithic LLMs to always-active on-device assistants, which continuously shape themselves to improve user experience. We believe that this necessitates a move towards more efficient and performant architectures, such that these assistants can both be trained and run on everyday devices (e.g. laptops and phones). As exemplified in Maple-Preview, we view ultra-low precision as being crucial to this new era of efficient, performant modeling.

At ultra-low bitwidths, matrix multiplication can be effectively replaced with additions, lowering the total arithmetic workload needed to infer through a model. With native support for low bitwidths and custom hardware that takes advantage of both the memory and arithmetic efficiency of such architectures, we find it easy to imagine a world where most inference is done on smaller, personalized models and infrequent, exceedingly difficult tasks are offloaded to cloud models.

Current approaches to low precision primarily focus on converting models trained in full precision to lower bitwidths. We view this as fundamentally the wrong approach; we think that this unnecessarily limits both performance (to being only some percentage of the full-precision model) and efficiency (by enforcing architectural constraints that may not be beneficial). We posit that in many ways, creating a high-performing, efficient model should be similar to creating simply a high-performing model.

As such, instead of focusing on how to make a performant model efficient, we believe it is most fruitful to dedicate substantial effort toward working on optimization, data, and more to improve model performance while simultaneously enforcing efficiency through an inference-aware architectural design loop, pushing the frontier in both directions.

We believe that the precision a model runs at should be the precision it learns at. At DeepGrove, we study how efficient models learn, rethinking architecture, training infrastructure, optimization, and hardware design to treat low precision as a first-class citizen. Maple-Preview is a natively trained ternary-weight network showing that low precision does not have to mean compromise.

### Architecture

Maple-Preview is a 20B-A1B reasoning model designed from the start for efficient on-device reasoning. We designed the Maple architecture in a hardware-aware manner, testing all considered configurations on our Mac mini for inference speed. Starting with a 30-layer, 224-expert configuration, we optimized to a 24-layer, 256-expert configuration as a compromise between model performance and inference efficiency. We additionally chose hybrid sliding-window and global attention to bound KV-cache growth.

### Evaluation

On benchmarks[1], Maple-Preview sets a new point on the Pareto frontier for both memory-to-performance and speed-to-performance, demonstrating its strong reasoning capabilities. However, we note that this preview is focused primarily on raw reasoning and, as such, may underperform on agentic benchmarks. We intend to continue improving general performance through extended training before Maple's full release.

BENCHMARK SCORES (%)

MODEL SIZE

MODEL	LCBV6	AIME 26	HMMT 26	GPQA-D	AVERAGE		TOTAL
PARAMS
	ACTIVE
PARAMS


Maple-Preview
	75.1	87.5	78.8	73.5	78.7		20.2B	1.49B

Maple-Preview (Flash)
	75.6	85.8	80.3	69.2	77.7		20.2B	1.49B

Qwen3.5 35B-A3B
	74.6	91.1	81.8	84.2	82.9		35B	3B

GLM 4.7 Flash
	64.0	89.2	81.1	75.2	77.4		30B	3B

Ternary Bonsai 27B
(Qwen3.6 27B)
	77.9	87.5	74.2	68.9	77.1		27.3B	–

Qwen3 30B-A3B
	66.0	88.3	78.8	73.4	76.6		30.5B	3.3B

Qwen3.5 9B
	65.6	86.7	71.2	81.7	76.3		9B	–

GPT-OSS 20B
	74.6	90.0	68.9	71.5	76.3		20.9B	3.6B

LFM2 24B-A2B
	21.9	23.2	17.4	47.0	27.4		24B	2B

### On-device Adaptation

User-preference alignment is typically done via context. We believe that in the future, models will learn preferences not through thousands of facts scattered across .md files but rather through adapting their weights. This helps the model retain subtle, user-specific details that text-based memories may miss, while addressing the scalability challenges of growing context.

Maple-Preview's light footprint enables on-device adaptation, possible due to the model’s speed, energy, and memory efficiency.

In our demo, while looking for recipes, a user comments that they have vegan dietary restrictions. Maple-Preview identifies this information as important and makes a tool call to tell itself to “dream” about it the following “night.”

In its “dream,” Maple-Preview generates a small set of data and trains itself. When the user asks Maple-Preview to recommend leather bags to buy (an adversarial example) the next “day,” the model is able to give tailored recommendations for bags with synthetic materials instead. “Dreaming” currently takes 10–20 minutes with peak memory utilization of 5.9 GB.

When we use Claude Sonnet 5 and save the same scenario in context, Sonnet 5 isn’t able to recognize this subtle detail and recommends real leather bags.

This is an early experiment, and we will share more details in the coming weeks.

### Future Work

This release of Maple-Preview represents early work in our journey toward efficient and adaptable intelligence. We note that Maple-Preview has undergone minimal post-training for agentic domains and only small-scale general reinforcement learning. We intend to scale agentic training, on-device learning methods, and reinforcement learning to push Maple-Preview further and improve model capabilities.

If this work interests you, please reach out at team@deepgrove.ai.

NOTES
During evaluation, we utilize an internal harness and a consistent system prompt that follows:
"You are a helpful and harmless assistant.\n\n"
"You are not allowed to use any tools."

### NOTES

During evaluation, we utilize an internal harness and a consistent system prompt that follows:
"You are a helpful and harmless assistant.\n\n"
"You are not allowed to use any tools."

---
## Images

![Incremental context-memory growth above a 640-token baseline through 131,072 tokens for Maple and comparison architectures.](images/01_context-scaling.svg)
![Grouped benchmark scores for Maple-Preview and four comparison models across LCBv6, AIME 2026, HMMT 2026, GPQA-D, and the average, using a consistent model order with Maple first.](images/02_benchmark-performance.svg)
![Projected resident model-weight and context-state memory at 131,072 tokens for Maple and comparison models.](images/03_model-context.svg)
![image](images/04_i_pxzM2ZDo3Ub-BEgIkE9.png)
![image](images/05_UPX5RQxiPGA-ZbBmArIKq.png)
![image](images/06_EsTgVtnM2IqVRKgPdfqcB.png)
![On-device decode speed versus benchmark performance for Maple-Preview with its dense and Flash heads and comparison models.](images/07_speed-frontier.svg)
![image](images/08_prism-mark.svg)
