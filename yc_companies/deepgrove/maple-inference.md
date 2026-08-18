# Running a 20B Language Model at 218 tokens/s on a Mac mini

**URL:** https://deepgrove.ai/maple-inference

---

### Scope

Maple targets interactive on-device inference, where one request generates one token at a time. At batch size 1, decode is mostly a sequence of matrix-vector products with low arithmetic intensity: relatively little arithmetic is performed for each byte moved from memory. Performance is therefore set primarily by memory bandwidth. All decode results below use this setting.

BUCKET	PER TOKEN	WHAT'S IN IT
Ternary layer weights (24 layers × 10.03 MB)	~240.6 MB	Packed codes plus the per-group scale and bias read by production MLX QMV for QKV, O, and 8 active experts
FlashHead approximate LM head	~24.3 MB	5.5 MB centroid scoring (4,748 clusters × 2,048 hidden, 4-bit) + 18.9 MB selected-subset scoring over the top-512 clusters
KV cache, gate weights, norms, residuals	~52 MB	6 full-attention layers read the full KV cache; 18 sliding-window layers cap at 512 tokens. Gate router weights stay in bf16, since routing is discrete and quantizing it changes which experts fire.
Total estimate	~317 MB	requested once per generated token at the benchmark's 640-token context

Dividing this estimate by the M4 Mac mini's 120 GB/s peak DRAM bandwidth gives 2.64 ms per token assuming zero compute time. To approach this bandwidth roofline, our kernels must read weights at high bandwidth and minimize time spent on compute.

317 MB ÷ 120 GB/s = 2.64 ms/token = 379 tokens/s (bandwidth roofline)

### Speed

We compare Maple-Preview and Maple-Preview with FlashHead, described later, against other models that fit within a 16 GB RAM budget, such as GPT-OSS-20B. Full-precision models such as Gemma 4 and the Qwen3.5 series are quantized to 4 bits.

MODEL	PRECISION	SIZE	PREFILL	DECODE

Maple-Preview (Flash)
	ternary	5.31 GB	1,075.0	218.0

Maple-Preview
	ternary	5.31 GB	1,075.0	169.6

Ternary Bonsai 27B (Qwen3.6 27B)
	ternary	7.17 GB	67.7	13.1

Bonsai-27B (Qwen3.6 27B)
	binary	3.80 GB	69.1	22.0

GPT-OSS-20B
	MXFP4-Q4	11.6 GB	255.0	45.9

Qwen3.5-9B
	Q4	5.95 GB	222.3	20.8

Gemma 4 12B
	Q4	10.7 GB	137.6	9.1

Gemma 4 E4B
	Q4	5.15 GB	629.1	35.5

Gemma 4 E2B
	Q4	3.55 GB	2,236.0	66.4

LFM2-24B-A2B
	Q4	14.4 GB	514.0	66.3

GLM-4.7-Flash
	Q4_K_M	18.3 GB	–	did not fit

Qwen3-30B-A3B
	Q4_K_M	18.6 GB	–	did not fit

Qwen3.5-35B-A3B
	Q4_K_M	22.0 GB	–	did not fit
Decode throughput in tokens/s on the same Apple M4 Mac mini, 16 GB, greedy decode, one seeded random 512-token prompt, and 128 generated tokens. Size is the on-disk checkpoint footprint.

### Decode overview

Maple uses different kernels for different parts of decode. The attention and expert projections are ternary, the router remains in higher precision, the KV cache is BF16, and the embedding and output head are 4-bit. At batch size 1, one token follows this path:

OPERATION	FORMAT	DECODE IMPLEMENTATION
Input embedding	4-bit	MLX embedding lookup
Residual + RMSNorm (twice per layer)	BF16, FP32 accumulation	maple_add_rms_norm
Attention QKV	ternary	MLX qmv
Q/K norm + partial RoPE	BF16, FP32 accumulation	maple_qk_norm_rope
KV cache + attention	BF16	MLX scaled dot-product attention
Attention output	ternary	MLX qmv
Router	BF16 weights, FP32 scores	maple_fused_router
Expert up + gate + down	ternary	MLX gather_qmv, 8 of 256 experts
Output head	4-bit	FlashHead + MLX gather_qmm on the measured MLX 0.32 build

### Ternary QMV

Much of Maple's decode work comes from ternary matrix-vector products. Each four-byte weight load contains 16 packed values, which the kernel must apply as −x, 0, or +x without first expanding them into a temporary matrix. We tested two inner loops for this operation.

Earlier ternary-kernel experiments

Ternary quantization1 reduces 16-bit weights to one of three values, {−1, 0, +1}, which we store as 2 bit codes. This gives an 8× compression over 16-bit weights, with a single alpha scale per output row restoring magnitude — one bf16 number per 2048 weights, so the scales cost 0.008 bits per weight and the effective rate is 2.01 bits. The result is that the memory requirements for matrix multiplication are dramatically reduced; the compute side becomes the dot product of an fp activation vector with a vector of values in {−1, 0, +1}.

Ternary weights imply that multiplication isn't strictly required for inference. Multiplying an activation by −1, 0, or +1 is a sign flip, a zero, or no change, so decoding reduces to a single problem: mapping the packed codes onto those three cases. The most direct approach treats the packed bits as small integers inside an ordinary multiply and add loop.

### Earlier ternary-kernel experiments

Ternary quantization1 reduces 16-bit weights to one of three values, {−1, 0, +1}, which we store as 2 bit codes. This gives an 8× compression over 16-bit weights, with a single alpha scale per output row restoring magnitude — one bf16 number per 2048 weights, so the scales cost 0.008 bits per weight and the effective rate is 2.01 bits. The result is that the memory requirements for matrix multiplication are dramatically reduced; the compute side becomes the dot product of an fp activation vector with a vector of values in {−1, 0, +1}.

Ternary weights imply that multiplication isn't strictly required for inference. Multiplying an activation by −1, 0, or +1 is a sign flip, a zero, or no change, so decoding reduces to a single problem: mapping the packed codes onto those three cases. The most direct approach treats the packed bits as small integers inside an ordinary multiply and add loop.

#### Approach 1: masked multiply

The packed values are unsigned: code 0 represents −1, code 1 represents 0, and code 2 represents +1. The dot product is therefore ∑ x[k] · (code[k] − 1).

The kernel masks each code from the packed bytes and multiplies it by the corresponding activation. It accumulates ∑ x · code and ∑ x together, then subtracts the latter to remove the code offset.

A byte contains four codes at bit offsets 0, 2, 4, and 6. MLX leaves each code in place after masking, so the four values are scaled by 1, 4, 16, and 64. The matching activations are divided by those factors before accumulation, avoiding shifts in the inner loop.

for (int i = 0; i < values_per_thread; i += 4) {
    sum    += xp[i] + xp[i+1] + xp[i+2] + xp[i+3];   // running sum
    xt[i]   = xp[i];                                  // unscaled
    xt[i+1] = xp[i+1] * 0.25f;                        // pre-divided by 4
    xt[i+2] = xp[i+2] * 0.0625f;                      // pre-divided by 16
    xt[i+3] = xp[i+3] * 0.015625f;                    // pre-divided by 64
}

float accum =
    (xt[ 0] * (wl[0] & 0x03) + xt[ 1] * (wl[0] & 0x0c) +
     xt[ 2] * (wl[0] & 0x30) + xt[ 3] * (wl[0] & 0xc0) +
     /* ... 10 more codes, bytes 1-3 ... */
     xt[14] * (wl[3] & 0x30) + xt[15] * (wl[3] & 0xc0));
result[row] += s[row] * (accum - sum);

#### Approach 2: select chains

The second loop replaces each multiply with two half-precision select operations.

Bit 0 indicates zero and bit 1 selects the sign. The two operations map an activation directly to −x, 0, or +x:

// one byte = 4 codes at bit positions [1:0], [3:2], [5:4], [7:6]
half h = select(select(-xv[0], xv[0], bool(b & 2u)),
                half(0), bool(b & 1u))
       + select(select(-xv[1], xv[1], bool((b >> 2) & 2u)),
                half(0), bool((b >> 2) & 1u))
       + /* ... two more codes per byte ... */;

CODE	BIT 1: SIGN	BIT 0: ZERO	RESULT
00	Choose −x	Keep	−x
01	Choose −x	Zero	0
10	Choose +x	Keep	+x
Bit 1 chooses the sign; bit 0 either keeps that value or replaces it with zero.

The first select chooses the sign; the second replaces code 1 with zero. Code 3 is unused. At source level, a four-byte weight load maps to 32 FP16 selects and 16 FP16 additions, followed by a small FP32 reduction.

On the base M4, this version was about 10% slower than MLX's masked-multiply loop. It reads the same weight data and adds bit extraction plus two dependent selects for every weight. The balance may change on a GPU with substantially more memory bandwidth.

### Unshipped experiment: row-scale expert QMV

In the MoE forward pass, the router scores 256 experts and activates the top 8. Each activated expert runs a small FFN: an up projection, a gate projection, a SiLU activation, and a down projection. The stock implementation reaches those weights through a gather and then a quantized matmul, and reads the standard affine layout, in which every group of 128 weights carries its own scale and bias.

Ternary does not require that repeated metadata. A row is {−a, 0, +a} for one a, and its bias is always −a, so the affine layout repeats a and −a for every 128-weight group. We prototyped a gathered QMV that would read the packed codes and one row scale, reducing the expert layout from 2.25 to about 2.01 bits per weight. This path is not in the released implementation and does not contribute to the reported 218 tokens/s result.

// maple_ternary_gather_qmv: one simdgroup per 4 output rows of one expert
uint expert = uint(inds[e_sel]);
const device uint* wbase = w + ((ulong)expert * NROWS + n0) * WORDS;

for (uint r = 0u; r < RPB; ++r) {
    uint word = wbase[r * WORDS + widx];          // 16 ternary codes
    for (uint i = 0u; i < 16u; ++i) {
        float c = float(int((word >> (2u * i)) & 3u) - 1);
        acc[r] += c * xf[i];
    }
}
for (uint r = 0u; r < RPB; ++r) {
    float t = simd_sum(acc[r]);
    if (lane == 0u) {
        float a = float(row_scales[(ulong)expert * NROWS + n0 + r]);
        y[row0 + r] = T_(t * a);                  // one scale, no bias
    }
}

The sixteen activations of each word are loaded once as four vec4s and reused across all four rows of the simdgroup, so every activation load is amortized four ways. A template parameter selects between a shared activation vector, which the fused up and gate projection wants, and a separate activation per expert, which the down projection wants.

#### Production path: MLX QMV

Maple uses MLX's masked-multiply implementation for every ternary projection. Dense attention projections use qmv; sparse expert projections use gather_qmv. Both dispatch the same fast 2-bit QMV core, with the gathered version adding an expert index to each matrix read.

#### Dense attention projections

At load time, Maple concatenates the query, key, and value weights. Decode runs one 2048 → 3072 QMV and splits the result into Q, K, and V. After attention, a second 2048 → 2048 QMV applies the output projection. These layers use MLX QuantizedLinear, which dispatches affine_qmv_fast for Maple's shapes. The attention operation itself uses MLX scaled dot-product attention.

#### Gathered expert projections

The router selects 8 of 256 experts. The expert layers pass those indices to mx.gather_qmm; for single-token decode, MLX dispatches affine_gather_qmv_fast and reads the selected expert matrices directly. It does not copy or scan the other 248 experts.

EXPERT QMV	MAPLE CONFIGURATION
MLX call	mx.gather_qmm
Metal function	affine_gather_qmv_fast
Weight format	2-bit affine · group size 128
Threadgroup	64 threads · two 32-lane SIMD groups
Tile	one selected expert · eight output rows · 512 input values per pass
Up + gate	8 selected experts · 2048 → 1024 each
Down	8 selected experts · 512 → 2048 each

The dense and gathered fast paths use the same tile. A 64-thread threadgroup contains two SIMD groups, each handling 4 output rows. A lane loads 16 activations and four bytes of weights per row. The 32 lanes cover 512 input elements per iteration, reduce the partial sums with simd_sum, and store 4 completed rows. For experts, the gather index changes the weight base address before this loop begins.

The function applies scale × accum + bias × sum(x). Maple sets scale = alpha and bias = −alpha, giving alpha × ∑ x(code − 1). The packed weights are never expanded into a temporary matrix.

Up and gate are concatenated along the output dimension. A single 2048 → 1024 QMV produces both 512-wide results; Maple splits them, applies the gated activation, and runs the 512 → 2048 down projection. At load time, each row's alpha is repeated into MLX's 128-weight group layout. The checkpoint stays near 2.01 bits per weight; the in-memory tensors include MLX's scale and bias metadata.

These dense and gathered QMV paths handle the ternary matrix-vector work in the reported 218 tokens/s result.

### Custom decode kernels

Standard MLX handles the quantized matrix-vector operations for attention, experts, and FlashHead. We add three custom Metal kernels to the decode path: maple_add_rms_norm, maple_qk_norm_rope, and maple_fused_router.

maple_add_rms_norm combines the residual add and RMSNorm, reading the 2048-element residual stream once and writing both the updated residual and normalized output. This replaces roughly four GPU launches with one while preserving Maple's BF16 rounding.

maple_qk_norm_rope assigns one SIMD group to each query or key head. It computes RMSNorm, applies the learned scale, and rotates the RoPE dimensions in one pass. Global-attention layers use the same path with rotation disabled.

Each kernel is tested on first use and falls back to the equivalent MLX operations if unavailable. The third kernel, maple_fused_router, is described next.

#### Fusing the router

Routing 1 token requires little arithmetic, but in our MLX 0.32 trace the expression produces 6 kernel launches: matrix multiplication, softmax, partition, index, sum, and divide. Across 24 layers, that is 144 launches per token. The remaining work covers only 256 router scores and 8 selected experts, so launch overhead dominates.

maple_fused_router reduces the route to one launch. Threadgroups write logits to an atomic scratch buffer; the last threadgroup runs softmax and top-8 selection, then writes the expert indices and normalized weights. This removes 120 launches per token.

### FlashHead: skipping 89% of the vocabulary

Maple's vocabulary has 151,936 tokens. Computing logits for all of them requires reading 175 MB of 4-bit quantized weights. At the bandwidth implied by the measured FlashHead delta below, this takes about 1.5 ms — about a quarter of the 5.9 ms step the model takes with the dense head — for a single matmul.

Maple-Preview (Flash) uses FlashHead, where output-head rows are grouped offline into 4,748 clusters of 32 using balanced spherical k-means.2 Decode first ranks the clusters, then computes 4-bit logits only for rows in the selected clusters:

Centroid scoring
[1, 2048] × [4748, 2048]
4-bit · 5.5 MB
Top-512
argpartition
4748 → 512
Selected-subset QMV
512 blocks of 32 rows
16,384 rows · 18.9 MB
Scatter
16K → 151,936 vocab
sparse logits
FlashHead pipeline. Centroid scoring narrows the candidate set, then a single gather over the winning clusters' 32-row blocks computes 4-bit logits for only the top 16K tokens.

Each cluster occupies 32 contiguous rows, so 512 selected clusters can be read as blocks rather than as 16,384 individual row gathers. We rank a cluster by centroid similarity multiplied by its largest member-row norm. Similarity alone can underrank a cluster containing a high-norm embedding. This score is heuristic, not an upper bound on the cluster's logits. The measured MLX 0.32 build uses gather_qmm with a cluster-ordered copy of the quantized head; builds that provide mx.fast.indexed_qmv can instead read selected rows from the original head.

FlashHead cluster selection
Not probed
Probed (top 512)
PROBED
Max row norm
0
h
Probe cutoff
Projection onto hidden state h
Why the probe is norm-weighted. A cluster's projection onto the hidden-state ray combines direction with its largest row norm. A cluster at a wider angle can still clear the cutoff when its maximum row norm is large enough; only clusters beyond the cutoff go to dense-head scoring.

DENSE 4-BIT HEAD	FLASHHEAD (P=512)
Rows scored	151,936	16,384
Weight data	175 MB	24 MB
Decode	169.6 tokens/s	218.0 tokens/s
Saved per step		1.31 ms

#### What does this cost in output quality?

Tokens whose embeddings sit in clusters outside the top 512 are assigned -inf logits and cannot be sampled. The 512 probes cover 16,384 of the 151,936 vocabulary entries, or about 11%. Greedy decoding matches the dense head whenever its argmax lies in that candidate set. Critical control tokens are always included. FlashHead is a single-stream decode path only: prefill and batched calls use the dense head. For sampling, we use temperature 1.0 with top-p 0.95 and top-k 20 within the truncated vocabulary; cluster selection remains deterministic.

### Future Work

The current release uses MLX's quantized matrix functions. We plan on releasing a further-optimized custom version soon. Speculative decoding is also worth testing, although verification is expensive for a sparse MoE, as draft tokens route to different experts, increasing the number of expert matrices read for each verification batch.

### How we measured

Measurements use the base M4 Mac mini ($599, 16 GB unified memory, 120 GB/s peak DRAM bandwidth), macOS 15.7.3, mlx3 0.32.0, and mlx-lm 0.31.3. Each result is averaged over five runs after one warm-up using the same seeded random 512-token prompt and 128 generated tokens.

python -m mlx_lm benchmark \
    --model deepgrove/Maple-20B-A1B-2bit-mlx --trust-remote-code \
    -p 512 -g 128 -n 5 --flash-head

Weights and setup are on Hugging Face; the reported measurements used commit efae3e7 of our custom MLX fork. For model architecture and capability results, return to the Maple-Preview model card.

REFERENCES
Ma, S., Wang, H., Ma, L., Wang, L., Wang, W., Huang, S., Dong, L., Wang, R., Xue, J., Wei, F. The Era of 1-bit LLMs: All Large Language Models are in 1.58 Bits. arXiv:2402.17764, 2024.
Tranheden, W., Ahmed, S., Dubhashi, D., Matthiesen, J., von Essen, H. FlashHead: Efficient Drop-In Replacement for the Classification Head in Language Model Inference. arXiv:2603.14591, 2026.
Hannun, A., Digani, J., Katharopoulos, A., Collobert, R. MLX: Efficient and flexible machine learning on Apple silicon. 2023. MLX 0.32.0 source

### REFERENCES

Ma, S., Wang, H., Ma, L., Wang, L., Wang, W., Huang, S., Dong, L., Wang, R., Xue, J., Wei, F. The Era of 1-bit LLMs: All Large Language Models are in 1.58 Bits. arXiv:2402.17764, 2024.
Tranheden, W., Ahmed, S., Dubhashi, D., Matthiesen, J., von Essen, H. FlashHead: Efficient Drop-In Replacement for the Classification Head in Language Model Inference. arXiv:2603.14591, 2026.
Hannun, A., Digani, J., Katharopoulos, A., Collobert, R. MLX: Efficient and flexible machine learning on Apple silicon. 2023. MLX 0.32.0 source
