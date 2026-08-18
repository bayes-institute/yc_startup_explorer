# How Veria AI Found an Arbitrary Proof Forgery in Aleo | Veria Labs

**URL:** https://verialabs.com/blog/forging-transactions-on-aleo
**Description:** How a weak Fiat-Shamir transcript allowed arbitrary transaction forgery on Aleo, and earned us a $65,000 bounty.

---

## How Veria AI Found an Arbitrary Proof Forgery in Aleo

Cayden
Jun 15, 2026
#zkvm
#cryptography
#bug-bounty

How a weak Fiat-Shamir transcript allowed arbitrary transaction forgery on Aleo, and earned us a $65,000 bounty.

### TL;DR

We pointed Veria AI at Aleo’s snarkVM and it autonomously found a way to siphon every token held on the chain.
The root cause: a missing Fiat-Shamir absorb caused arbitrary proof forgery.
The issue: anyone could send any transaction from any known wallet address.
The result: Veria alerted core developers who immediately rolled out a fix to validators.
The Aleo team was able to scan all mainnet and testnet transactions and conclude that the vulnerability had not been exploited.

### About Us

At Veria Labs, we build AI pentesting agents that automatically find and fix security vulnerabilities in your application. Founded by members of the #1 competitive hacking team in the U.S., we’ve found critical vulnerabilities in every company we’ve worked with, from small startups to enterprise giants.

Think we can help secure your systems? We’d love to chat! Book a call here.

### The Veria Labs AI Agent

From the beginning of the company, our mission has focused on building an AI agent that can find vulnerabilities no human security engineer has found before, inside extremely dense and large codebases. What better proving ground than a zkVM?

zkVMs are among the hardest codebases to audit in all of security, for three main reasons:

Abstract algebra & pairings: The core of a zkVM is built on polynomials, commitment schemes, and bilinear pairings. This math demands heavy specialization to audit correctly.
The SNARK protocol: Above all the classical cryptography sits the SNARK itself. It contains multiple rounds of polynomial commitments, stitched together by a Fiat-Shamir transform to make it non-interactive.
The VM: The virtual machine itself is another vector, responsible for generating proofs and verifying state changes.

An agent capable of finding vulnerabilities in a zkVM must handle all three factors simultaneously and reason precisely about where a vulnerability does (and does not) exist.

### What is Aleo?

Aleo is a privacy-preserving Layer 1 blockchain with a native token (ALEO). By using zero-knowledge proofs, it lets transaction data stay completely private while remaining verifiable on chain.

Every transaction on Aleo is a zk proof. Whether it’s an interaction with a smart contract or a normal transfer, the user proves authorization of the transfer, the total amount of tokens, and that no new money was created, all without revealing who sent what to whom. To make this work, Aleo built their own zkVM (snarkVM) as a general library for arbitrary zk proof generation and verification. snarkVM is then wired into the consensus layer (snarkOS) so every validator on the network runs the same verification logic for every transaction.

Aleo’s snarkVM has gone through multiple rounds of audits from top-tier auditing and pentesting firms, plus continuous internal security review, tooling, and a live bug bounty. That made it the perfect place to stress-test our agent. If you can forge one of these proofs, you don’t just break the zkVM, you break the entire chain.

### How Our AI Found It

We left our agent to look through the codebase and ping us whenever it found a bug.

After four hours, it came back with a vulnerability in the polynomial commitment scheme implementation inside snarkVM. Coming from a deep cryptography background, I of course hopped on it immediately to fully confirm and validate the bug. After skimming through snarkVM and cross-referencing how it was used in snarkOS, it was clear the agent had found a critical vulnerability affecting the entire value of the chain.

In short, here’s how it got there:

The agent first spread throughout the codebase, mapping areas likely to contain bugs. On one of its paths, it walked through Varuna, Aleo’s SNARK algorithm. Going through the algorithm round by round, it traced the Fiat-Shamir sponge across all five rounds of the protocol.

When the agent arrived at the last round of Varuna, it found that the very last check (the batched polynomial commitment verification) had a vulnerability: the verifier was squeezing random batch weights without absorbing the witness values they were supposed to bind.

With the bug identified, the agent was tasked to extrapolate it to the entirety of the zkVM. It walked the call graph upward from the vulnerable function all the way to the entrypoint where a user inputs data, and constructed a full PoC to prove it worked. Completely autonomously.

### The Longggggg Background

This will get quite math-heavy. Bear with us. Skip to the vulnerability section if this gets too boring.

#### KZG10

KZG10 is a polynomial commitment scheme that powers the snarkVM. It lets the prover commit to a polynomial 
𝑝
(
𝑥
)
∈
𝔽
[
𝑥
]
 with an elliptic curve point, then prove the evaluation 
𝑝
(
𝑧
)
=
𝑣
 at any point 
𝑧
 with a curve point as an opening proof. snarkVM uses KZG10 over the BLS12-377 pairing curve 
𝐸
 with prime fields 
𝔽
𝑟
 as its scalar field and 
𝔽
𝑞
 as its base field.

The public parameters are 
𝔾
1
,
𝔾
2
,
 and 
𝔾
𝑇
, with generators 
𝐺
1
∈
𝔾
1
,
𝐺
2
∈
𝔾
2
 and a bilinear pairing 
𝑒
:
𝔾
𝟙
×
𝔾
𝟚
→
𝔾
𝑇
.

##### Setup

KZG10 requires a trusted setup, which snarkVM implements with “powers of 
𝜏
” in both source groups of pairings. Let 
𝑑
 be the maximum degree of the committed polynomials (publicly chosen).

𝗌
𝗋
𝗌
=
(
[
1
]
1
,
 
[
𝜏
]
1
,
 
[
𝜏
2
]
1
,
 
…
,
 
[
𝜏
𝑑
]
1
,
 
[
1
]
2
,
 
[
𝜏
]
2
,
.
.
.
)

where 
[
𝑥
]
1
=
𝑥
⋅
𝐺
1
∈
𝔾
1
, 
[
𝑥
]
2
=
𝑥
⋅
𝐺
2
∈
𝔾
2
, and the private value 
𝜏
∈
𝔽
𝑟
 is discarded after setup.

##### Commit & Open

A commitment to 
𝑝
(
𝑥
)
=
∑
𝑖
𝑐
𝑖
𝑥
𝑖
 is 
𝑝
 evaluated at 
𝜏
 “in the exponent”:

𝐶
=
[
𝑝
(
𝜏
)
]
1
=
∑
𝑖
𝑐
𝑖
⋅
[
𝜏
𝑖
]
1
∈
𝔾
1

To open at a point 
𝑧
, the prover constructs the quotient polynomial

𝑞
(
𝑥
)
=
𝑝
(
𝑥
)
−
𝑣
𝑥
−
𝑧

(which is a polynomial iff 
𝑝
(
𝑧
)
=
𝑣
, by the factor theorem) and outputs the witness 
𝑊
=
[
𝑞
(
𝜏
)
]
1
. Then, reveal 
(
𝑧
,
𝑣
,
𝑊
)
.

##### Verify

Using the bilinear pairing 
𝑒
:
𝔾
1
×
𝔾
2
→
𝔾
𝑇
, the verifier checks:

𝑒
(
𝐶
−
[
𝑣
]
1
,
 
[
1
]
2
)
=
?
𝑒
(
𝑊
,
 
[
𝜏
−
𝑧
]
2
)

This holds iff 
𝑝
(
𝜏
)
−
𝑣
=
(
𝜏
−
𝑧
)
⋅
𝑞
(
𝜏
)
 i.e., iff 
𝑧
 is genuinely a root of 
𝑝
(
𝑥
)
−
𝑣
, which is the statement 
𝑝
(
𝑧
)
=
𝑣
. KZG10’s soundness property rests on the prover not knowing 
𝜏
. In order to forge a proof for a false evaluation 
𝑣
, the prover would need to compute 
[
1
𝜏
−
𝑧
]
1
 from 
𝗌
𝗋
𝗌
. This is assumed to be hard.

#### SonicKZG10 Batch Verification

In a zkSNARK, many polynomials must open at many different points. For example, a single Aleo transaction’s proof opens roughly a dozen Varuna polynomials at three different challenge points 
𝛼
,
𝛽
,
𝛾
. Performing one pairing per opening would be horrendously slow in transaction verification, so the SonicKZG10 layer in algorithms/src/polycommit/sonic_pc/mod.rs compresses the batch into a single pairing equation.

Why does this matter so much? Pairings are among the most expensive operations the verifier performs. Every validator on the network must independently re-run this verification for every transaction before accepting it into a block. A naive scheme with one pairing per opening, dozens per transaction, and dozens of transactions per block would heavily inflate validation time. Batching amortizes all of those openings into a single pairing check, keeping Aleo fast.

The verifier samples two kinds of random scalars:

Combine all polynomials opened at the same point 
𝑧
𝑗
 into one virtual polynomial. For a query group at point 
𝑧
𝑗
 containing 
𝑝
1
,
𝑗
,
…
,
𝑝
𝑘
,
𝑗
 with commitments 
𝐶
𝑖
,
𝑗
 and evaluations 
𝑣
𝑖
,
𝑗
, define: 
𝐶
~
𝑗
=
∑
𝑖
𝜉
𝑖
,
𝑗
⋅
𝐶
𝑖
,
𝑗
,
𝑣
~
𝑗
=
∑
𝑖
𝜉
𝑖
,
𝑗
⋅
𝑣
𝑖
,
𝑗
Combine the per-point checks across different points 
𝑧
𝑗
.

Then the full aggregated check becomes:

𝑒
(
∑
𝑗
𝜌
𝑗
⋅
(
𝐶
~
𝑗
−
[
𝑣
~
𝑗
]
1
+
𝑧
𝑗
⋅
𝑊
𝑗
)
,
 
[
1
]
2
)
=
?
𝑒
(
∑
𝑗
𝜌
𝑗
⋅
𝑊
𝑗
,
 
[
𝜏
]
2
)

#### Fiat-Shamir

The challenges 
𝜉
𝑖
,
𝑗
 and 
𝜌
𝑗
 are derived non-interactively via the Fiat-Shamir transform. snarkVM uses a Poseidon sponge 
𝒮
 over the BLS12-377 base field 
𝔽
𝑞
 (see crypto_hash::PoseidonSponge). Both parties update the sponge identically:

𝜌
𝑗
+
1
←
𝒮
.
squeeze_short_nonnative_field_element
(
)

𝒮
.
absorb
(
all prover messages so far
)

In order for this to satisfy the soundness property, every prover message that a challenge is meant to bind must be absorbed into the sponge before that challenge is squeezed.

If a prover can choose any message after a challenge that the challenge was supposed to constrain, the randomness goes away and a false proof can be constructed by effectively predicting the random value.

### The Vulnerability

Aleo’s snarkVM uses Varuna, a variant of Marlin. Each Aleo transaction carries a Varuna proof attesting that every transition (function call) inside the transaction satisfies its program’s R1CS constraint system.

Stripping out all blockchain-related code, the main zk function for attacking is VarunaSNARK::verify_batch.

Inside this function, the verifier runs the Algebraic Holographic Proof (AHP) round-by-round, absorbing prover commitments and sampling challenges as it goes. The polynomials that ultimately get opened by SonicKZG10 include:

Polynomial	AHP Round	Query Point	What it encodes

𝑤
𝑖
 (one per batch instance)	1	
𝛽
	The private witness for transition 
𝑖


𝗆
𝖺
𝗌
𝗄
𝗉
𝗈
𝗅
𝗒
	1	
𝛽
	Zero-knowledge masking (only in ZK mode)

ℎ
0
	2	
𝛼
	Rowcheck quotient

𝑔
1
,
 
ℎ
1
	3	
𝛽
	Univariate-sumcheck residual and quotient

𝑔
𝑎
,
 
𝑔
𝑏
,
 
𝑔
𝑐
 (per circuit)	4	
𝛾
	Matrix-sumcheck residuals for 
𝐴
,
𝐵
,
𝐶


ℎ
2
	5	
𝛾
	Matrix-sumcheck quotient

These get reorganized into linear combinations (e.g. the rowcheck LC at 
𝛼
, the lineval LC at 
𝛽
, the matrix-sumcheck LC at 
𝛾
) and handed to SonicKZG10 as a QuerySet with three distinct query points. On line 1057 of varuna.rs, the sponge has absorbed every commitment from rounds 1–5 plus all claimed evaluations. Then, it passes everything to SonicKZG10::check_combinations (which delegates to batch_check).

### The Impact

Suppose an attacker wants to forge a proof that transfers tokens from a wallet they don’t own to their own wallet (stealing funds). They run the verifier’s AHP rounds against arbitrarily chosen commitments and evaluations, computing the residual the verifier would see for each query group.

In the PoC, we predicted the random values and constructed witness values that would satisfy the constraints of proof verification and the circuit.

Concretely, this bug lets anyone:

Pick any wallet on the chain.
Construct a transaction draining that wallet into one the attacker controls.
Generate a forged proof asserting “I am allowed to authorize this transaction and transfer all funds” (which is entirely false).
Broadcast the transaction to the chain and steal the funds.

A forged proof on Aleo doesn’t just mean “an invalid proof gets accepted,” it means “an invalid transaction is accepted and committed to the blockchain.” The signature checks, balance checks, and authorization checks are all bypassed by the forged proof. And because this is a blockchain, once the transaction is broadcast there is no recovery or rollback.

### Remediation & Thoughts

Because the vulnerability originated in batch verification rather than some other silently corruptible state-transition, every historical transaction on the chain still carries a proof that can be re-examined. Once the patch was in place, the Aleo team was able to scan all mainnet and testnet transactions and conclude that the vulnerability had not been exploited. No funds were stolen, and the integrity of the shielded pool remains intact.

Could this have been caught earlier? Up until this writeup, Aleo’s snarkVM had gone through multiple rounds of audits from multiple auditing firms. In this case, it seems the issue was missed during the auditing review period. It’s also worth mentioning that formal verification over the Varuna implementation would have caught this bug.

### Timeline

04/29/2026 - Vulnerability was identified by our agent
04/30/2026 - Vulnerability was PoC’d and submitted to bug bounty
05/01/2026 - Vulnerability was verified by the Aleo team and patches were issued the same night
05/03/2026 - Patches were tested and rolled out to every validator on mainnet
05/05/2026 - Veria AI receives the maximum bounty

### PoC
