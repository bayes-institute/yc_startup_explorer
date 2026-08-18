# Catching bugs with fractional proofs | Theorem

**URL:** https://theorem.dev/blog/catching-bugs-with-fractional-proofs/
**Description:** Fractional proof decomposition fuses partial evaluation and property-based testing to scale testing compute logarithmically with bug rarity, instead of linearly.

---

## Catching bugs with fractional proofs

JASON GROSS
OCTOBER 7, 2025

### Introduction

Most large projects have a limited compute budget for testing, lest it slow down the CI pipeline. This means missing rare edge cases until customers find them in production. I love formal verification! And I want to bring the power of reasoning about program structure to testing. In this blog post, I will briefly introduce fractional proof decomposition, our new technique that makes testing compute scale logarithmically with bug rarity instead of linearly.

As a demo, I’ll walk through how this approach would have caught Anthropic’s recent approximate top-K bug. Note that we generate these unit tests without relying on the bug reproducer code, using just the high-level specification of top-K sampling.

FRACTIONAL PROOFS ARE THE BEST OF ALL WORLDS
COMPUTEEFFICIENCY
DEVACCURACY
DEVSPEED
UNIT-TESTPBTS
PROOFS
END-TO-ENDPBTS
FRACTIONALPROOFS
FIGURE 1: Unit-level PBTs are fast but miss edge cases. Proofs offer exhaustive coverage but require extensive reasoning and code refactoring. End-to-end PBTs have coverage but are not compute efficient. Fractional proofs sit at the intersection, using proof decomposition to generate targeted unit tests that balance compute efficiency, developer accuracy, and speed.

### Top-K sampling

For background, Anthropic shared that a bug in the TPU implementation of approximate top-K was causing the most likely token to sometimes be excluded. This kind of bug usually slips through to production because exhaustively testing every behavior is just not feasible. After discovering the bug, Anthropic provided a simple reproducer, but it is the sort of test you only manage to write after a laborious bug minimization process.

We used fractional proof decomposition to automatically generate the unit test without the benefit of hindsight. You can run the unit test on colab. This technique is generally applicable to any codebase: rare bugs can be systematically found if testing pipelines use fractional proof decomposition.

@given(k=st.integers(min_value=0, max_value=TOP_K_RANGE), arr=arr_strategy)

def test_approx_max_k(k, arr):

    N = len(arr)

    k = int(k % min(N - MIN_TOP_K, TOP_K_RANGE)) + MIN_TOP_K



    approx_values, _ = lax.approx_max_k(arr, k=k)

    assert jnp.max(approx_values) == jnp.max(arr), \

FIGURE 2: Top-K sampling should always have some chance of picking the most likely token. We encode this property with a PBT (property-based test) for max(approximate_top_k(arr, k=k)) == max(arr). If the implementation of lax.approx_max_k is correct, we should expect the test to pass because the approximate top-K algorithm is implemented by dividing data points into L bins and computing the true max in each bin. L is chosen based on the desired average recall r as 
𝐿
≈
𝑘
−
1
1
−
𝑟
L≈
1−r
k−1
	​

.

### Fractional proof decomposition

There are three steps to fractional proof decomposition.

Writing systematic PBTs
Step 1
Encode your theorem as an
end-to-end PBT.
PBT
Reasoning
steps help to
systematically decompose the
end-to-end PBT
Step 2
Recursively decompose
larger PBTs.
Step 3
When you've decomposed
PBTs enough that fuzzing
is feasible, stop and fuzz.
FIGURE 3: We encode theorems as property-based tests (PBTs), then recursively decompose them into smaller sub-theorems using reasoning, and fuzz the theorems, aka run PBTs, once the decomposition creates compute efficient unit-level PBTs.

#### Step 1: Identify the theorem and encode it as a PBT

A theorem is just the property that your implementation must satisfy, and can be encoded as a PBT. If you code in Python, I highly recommend the Hypothesis framework. We call the top-level theorem an end-to-end PBT because it corresponds to the end-to-end behavior of the function.

You can think of the PBT execution trace as a fractional version of the brute-force proof. A proof is to a theorem what the PBT execution is to the PBT code.

THEOREM
(STATEMENT)
PROOF
(VERIFICATION)
PBT CODE
(SPECIFICATION)
PBT EXECUTION
(FUZZING)

Why combine proofs and PBTs? Standard PBTs are compute efficient but prone to gaps: developers miss edge cases, and rare bugs slip into production. Proofs solve this with modular steps that decompose and incorporate reasoning, revealing what cases we're missing—but they're computationally impractical.

For the top-K bug, the theorem is:

∀
 prompt
,
𝑘
,
 
𝐿
𝐿
𝑀
top-1
(
prompt
)
∈
𝐿
𝐿
𝑀
top-
𝑘
(
prompt
)
∀ prompt,k, LLM
top-1
	​

(prompt)∈LLM
top-k
	​

(prompt)

In words: for any prompt, the most likely next token should always be somewhere in the top-K candidates. Now, we encode this as an end-to-end PBT. Since the end-to-end PBT does not need to run on TPU, we set up a different colab.

@given(prompt=st.text(min_size=1, max_size=MAX_SIZE), k=st.integers(1, VOCAB_SIZE))

@settings(max_examples=50, deadline=None)

def test_top_token_present(prompt, k):

  greedy_params = SamplingParams(temperature=0.0, max_tokens=1, logprobs=1)

  topk_params   = SamplingParams(temperature=1.0, max_tokens=1, logprobs=MAX_LOGPROBS, top_k=k)

  most_likely_token = llm.generate([prompt], greedy_params, use_tqdm=False)[0].outputs[0].token_ids[0]

  logprobs          = llm.generate([prompt],   topk_params, use_tqdm=False)[0].outputs[0].logprobs[0]



  assert most_likely_token in logprobs

FIGURE 4: The theorem stating that the most likely token should always be included in the top-K tokens, encoded as a PBT.

#### Step 2: Recursively decompose into smaller theorems

This is where we break the linearly scaling test compute requirement. We decompose the end-to-end property into a collection of smaller sub-properties, each also encoded as a PBT. These sub-properties are intermediate results that compose to establish the original end-to-end behavior.

For the top-K bug, decomposition gives us three theorems:

max(approximate_top_k(arr, k=k)) == max(arr) (true max always included) 1
On any input tokens, the logits are finite (not ∞ and not NaN)
In vLLM, the token ids are the same as the logprobs dict keys

You can think of PBTs as fractional components of the brute-force proof. Just as you would optimize the brute-force proof by decomposing properties into logical sub-properties via reasoning (the technique better known as partial evaluation), we’re applying reasoning to decompose the fractional brute-force proofs.

The reasoning bootstraps trust in PBT coverage—so even though you’re not exhaustively checking every single input like a formal proof, you get systematic understanding of your programs, and control over how you spend your testing compute. We’re calling this sampling technique fractional proofs.

#### Step 3: Keep decomposing until the input space is small enough to be compute efficient

The criteria for stopping decomposition are:

Each sub-test runs sufficiently quickly
Each sub-test covers enough of its input distribution to catch bugs at the complexity level of the code being tested
The sub-properties provably compose to cover the full end-to-end property

We found the top-K bug in about 10 minutes of sampling. But we found the XLA:TPU bug (also discussed in Anthropic’s post), involving an issue with excess-precision, in just a few seconds. 2

### Efficiency in testing compute

Systematic decomposition catches rare bugs without sacrificing developer speed or compute efficiency. Instead of scaling compute in proportion to the rarity of the bug, fractional proofs scale compute as the logarithm of rarity.

pbt compute
∼
log
⁡
(
total cases
failing cases
)
pbt compute∼log(
failing cases
total cases
	​

)

This isn’t a toy example, and we can straightforwardly extend the approximate top-K example in this post to real-world codebases. For example, top-K can be decomposed into a sequence of PBTs testing how libtpu implements the algorithm described in its reference paper. Or, we can use this reasoning to establish how single-TPU behavior composes into cluster behavior.

At Theorem, we’re training models that can automatically reason about program correctness. If you want to catch bugs earlier and make your devs happy, send me an email.

More generally, for any k' <= k, at most floor(k'(L-1)/L) of the true top k' values are excluded. ↩︎

Because the older version of Anthropic’s code includes more computation around approximate top-K, we decompose the theorem max(top_k_computation(arr, k=k)) == max(arr) into: max(arr) >= min(arr) and max(softmax(arr)) >= min(top_k(softmax(arr), k=k)). You can find the work at the bottom of the same colab notebook. ↩︎
