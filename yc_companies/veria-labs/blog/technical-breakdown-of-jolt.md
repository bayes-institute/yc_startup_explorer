# A Technical Breakdown of Jolt's Cryptography (and the exploit) | Veria Labs

**URL:** https://verialabs.com/blog/technical-breakdown-of-jolt
**Description:** The mathematics of the missing Dory commitments behind the Jolt exploit.

---

## A Technical Breakdown of Jolt's Cryptography (and the exploit)

Cayden
Jul 13, 2026
#zkvm
#cryptography

The mathematics of the missing Dory commitments behind the Jolt exploit.

### TL;DR

Ordering of Fiat-Shamir in Sumcheck
Missing constraint in the Dory proving library
Exploiting the constraint and backsolving from the Fiat-Shamir ordering
is_seven(6) == true (6 == 7)

### About Us

At Veria Labs, we build AI pentesting agents that automatically find and fix security vulnerabilities in your application. Founded by members of the #1 competitive hacking team in the U.S., we’ve found critical vulnerabilities in every company we’ve worked with, from small startups to enterprise giants.

Think we can help secure your systems? We’d love to chat! Book a call here.

### What is Jolt?

We’ve covered Jolt in our other blog but in brief, Jolt is a zkVM for RISC-V built as a general purpose zkVM for proving arbitrary executions. While it can be used as a standalone library, Jolt is expected to be the backbone of the new Zero L1 chain currently being developed by LayerZero.

Jolt will facilitate private payments on the Zero network. This allows anyone to verify transactions without seeing details like wallet addresses, amounts, etc.

### Vulnerability Details

This section covers the math, the vulnerabilities, and how they were chained. As always, this may get quite messy.

#### Background

From a program to polynomials: A zkVM proves “this program ran correctly and produced this output.” Jolt encodes the execution trace as a family of multilinear polynomials 
{
𝑃
𝑖
}
𝑖
∈
[
𝑚
]
 over the BN254 scalar field 
𝔽
=
𝔽
𝑟
, where each 
𝑃
𝑖
:
𝔽
𝑛
→
𝔽
 is the multilinear extension of its values on the boolean hypercube,

𝑃
𝑖
(
𝐱
)
=
∑
𝐛
∈
{
0,1
}
𝑛
𝑃
𝑖
(
𝐛
)
∏
𝑘
=
1
𝑛
(
𝑥
𝑘
𝑏
𝑘
+
(
1
−
𝑥
𝑘
)
(
1
−
𝑏
𝑘
)
)
,
𝐱
∈
𝔽
𝑛
.

Checking the program reduces to checking a system of claims over the 
{
𝑃
𝑖
}
.

Sumcheck. The sumcheck step certifies that a polynomial 
𝑔
=
∑
𝑖
𝜆
𝑖
𝑔
𝑖
 sums to a claimed value 
𝐶
 over the hypercube without the verifier recomputing the sum:

𝐶
=
?
∑
𝐱
∈
{
0,1
}
𝑛
𝑔
(
𝐱
)
,
𝜆
𝑖
=
ℋ
(
𝜏
)
∈
𝔽
.

It runs one variable at a time. In round 
𝑗
 the prover sends the univariate restriction

#### The Ordering of Fiat-Shamir in Sumcheck

The ZK sumcheck fixes its random challenges before the prover commits to the hidden output claims. The batching coefficients 
𝜆
 are drawn up front, the round polynomials are folded to produce 
𝐫
, and only afterwards are the hidden output claims added into the transcript:

By the time the openings 
𝖢
𝗈
𝗆
(
𝑣
𝑖
;
𝜌
𝑖
)
 enter 
𝜏
, every challenge that will test them is fixed. Write 
𝝌
=
(
𝜆
,
𝐫
,
…
)
 for those challenges and 
Φ
(
𝐯
,
𝝌
)
=
0
 for the BlindFold output constraint the openings must satisfy. There’s no way around this ordering: the output claims are values 
𝑝
(
𝐫
)
, and 
𝐫
 (like 
𝜆
) is the sumcheck’s challenge stream, so the claims don’t exist until the challenges that produce them are already drawn. Binding the openings is intended to be left entirely to the Stage 8 opening proof.

Technically, that does give a modified prover some help. With 
𝝌
 known first, and 
Φ
 affine in each opening, changing one coordinate 
𝑣
𝑘
 by 
𝛿
 moves the constraint along a straight line,

Φ
(
𝐯
+
𝛿
,
𝐞
𝑘
,
,
𝝌
)
;
=
;
Φ
(
𝐯
,
𝝌
)
+
𝛿
⋅
𝜕
𝑣
𝑘
Φ
,
𝜕
𝑣
𝑘
Φ
≠
0
,

so the offset that lands it back on zero is just 
𝛿
⋆
=
−
,
Φ
(
𝐯
,
𝝌
)
/
𝜕
𝑣
𝑘
Φ
. The prover shifts the hidden opening and re-commits; the only thing that changes is the freshly-formed 
𝖢
𝗈
𝗆
(
𝑣
𝑘
;
𝜌
𝑘
)
, which nothing has constrained yet:

#### The Vulnerability: Missing Constraint in Dory Dependency

Jolt calls the Dory library for all proving/verifying related to Dory. In Dory’s zk verifier, it never ties the proof to the point it is supposed to be evaluated at. Stage 8 first collapses all the committed polynomials into a joint opening 
(
𝒞
∗
,
 
𝐫
,
 
𝑦
∗
)
 with 
𝒞
∗
=
∑
𝑖
𝛾
𝑖
𝒞
𝑖
, and hands it to verify_zk with the point 
𝐫
 but no value, since in ZK the evaluation stays concealed as 
𝑦
com
=
𝖢
𝗈
𝗆
(
𝑦
∗
;
⋅
)
:

Following this call into the Dory function dory-pcs::verify_evaluation_proof in the dependency, the whole thing turns on a single group element 
𝑒
2
∈
𝔾
2
 that anchors the final pairing identity. In the transparent (non-ZK) path, 
𝑒
2
 is built from the claimed value which ties both the value 
𝑦
 and the point 
𝐳
 into the equation:

(𝐭𝐫𝐚𝐧𝐬𝐩𝐚𝐫𝐞𝐧𝐭)
𝑒
2
=
𝑦
⋅
𝑔
2
,
verify 
 
∏
𝑘
𝑒
(
𝐿
𝑘
(
𝐳
)
,
𝑅
𝑘
)
=
𝒞
⋅
𝑒
(
⋅
,
𝑒
2
)
.

In ZK mode though, it reads 
𝑒
2
 from the proof and discards 
𝑦
 entirely:

(𝐳𝐤)
𝑒
2
←
𝜋
.
𝑒
2
 
 
(
prover-chosen
)
,
𝑦
 
unused
,
𝑦
com
←
𝜋
.
𝑦
com
.

#### The Full Exploit

For the PoC, our agent setup a simple Rust program of:

with the goal of forging a proof to claim is_seven(6) == true.

Since the vulnerability allows an attacker to forge a Dory proof, the first observation on the ordering of the sumcheck can be backsolved before abusing the Dory commitment. The attack runs in 2 main steps. Let 
𝐲
∗
∈
{
0,1
}
8
 be the public output region. In an honest case: 
𝗂𝗌_𝗌𝖾𝗏𝖾𝗇
(
6
)
 produces 
𝑦
0
∗
=
0
 (false).

First, flip the public output bit (from false to true) and rewrite the single store instruction that writes it, so the trace claims the flipped value:

𝑦
0
∗
↦
𝑦
0
∗
⊕︎
1
,
rewrite the unique 
𝖲
𝖡
/
𝖲
𝖧
/
𝖲
𝖶
/
𝖲
𝖣
→
𝚙𝚘𝚜𝚝_𝚟𝚊𝚕𝚞𝚎
.

### Impact in the zkVM

This is a total break of soundness in ZK mode. For an arbitrary false statement 
𝑆
 there exists an constructible 
𝜋
 with 
𝖵
𝖾
𝗋
𝗂
𝖿
𝗒
zk
(
𝑆
,
𝜋
)
=
1
, against the unchanged verifier. The transparent path, binding both 
𝑦
 (via 
𝑒
2
=
𝑦
⋅
𝑔
2
) and 
𝐳
, is unaffected.

Since Jolt is used as a general purpose zkVM as well as being the backbone of the Zero L1 chain, this makes it the highest impact for a zkVM. On the blockchain, depending on how it will be used, can most likely be used to forge false transactions or introduce an infinite mint.

### Remediation

Patching the Dory vulnerability can be done in either the library or Jolt itself. Bind the opening point. The cleanest fix would be to directly patch this on the Dory library side. That said, there is a comment that claims the caller must bind this before calling any Dory functions. So, to fix this on the Jolt side, we can apply the patch:

With this in place an honest proof still verifies, and a proof produced at a different point is rejected:

### Conclusion

This is a result of feature and a missing check that were chained together to fulfill the full exploit chain. While each on there own are not exploitable, exploiting both at the same time allows for complete proof forgery. The Dory vulnerability was reported to a16z which was quickly patched.

Fixes from the team are listed here:

On the Jolt side, https://github.com/a16z/jolt/pull/1664 and on the Dory side: https://github.com/a16z/dory/pull/23

### PoC

All files related to the PoC can be found in this GitHub repo:

https://github.com/verialabs/Jolt-PoC
