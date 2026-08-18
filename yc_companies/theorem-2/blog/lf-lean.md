# lf-lean: The frontier of verified software engineering | Theorem

**URL:** https://theorem.dev/blog/lf-lean/
**Description:** lf-lean is a verified translation from Rocq to Lean of all 1,276 statements in Logical Foundations, done by frontier AI 350× faster than humans.

---

## lf-lean: The frontier of verified software engineering

THEOREM TEAM
FEBRUARY 5, 2026

2025
2026
30m
1h
1h 30m
2h
2h 30m
3h
3h 30m
4h
4h 30m
5h
Time horizon on unverified software engineering
Time horizon on verified software engineering
Early time horizon on verified software engineering
o1
3.7 Sonnet
o3
Grok 4
GPT-5
GPT-5.1 Codex Max
Opus 4.5
AlphaVerus
FVAPPS
Verina
lf-lean
Verified software engineering,code automatically proven correct
Unverified software engineering,bottlenecked on human review
↑ time horizon (human equiv.)
release date →

FIGURE 1. Closing the Gap Between Verified and Unverified Software Engineering. Adapted from METR's Time Horizon plot, including software verification benchmarks where AIs write code and then prove it correct. We plot only the time horizon for implementation (not verification). lf-lean gives us our first measurement of where verified software engineering capability actually is, and the early signal is surprisingly encouraging.

### Introduction

As AIs automate increasingly complex software tasks, one question gets harder to answer: how do we know the code they produce is correct? The standard approach of reviewing AI-generated code and its tests doesn’t scale. Human review effort grows proportionally with code volume, while AI code generation capacity grows exponentially.1 
1 Frontier software engineering typically results in multiplicative bug growth; many bugs are subtle and interaction-driven, and their count grows super-linearly with code length and complexity. See Appendix C.
If this trend continues, we’re headed toward a world where code deployment is bottlenecked on human review capacity, or just deployed without review.

We took a different approach: task-level specification generators. Instead of reviewing each piece of generated code individually, we review a correctness specification once for an entire class of tasks, and that one specification covers every instance of the task across any codebase. It works because for many important software transformations (translation, optimization, refactoring), we can define what “correct” means generically, without reference to any specific codebase. And as codebase complexity increases, a lot of feature implementation is a semantics-preserving transformation of existing features, so the correctness specification for the new feature falls out as a corollary of the specification for the existing ones. That buys us two kinds of scale: we can work on many more codebases simultaneously, and what works on simple codebases extends to arbitrarily complex ones.

We prototyped task-level specification generation with rocq-dove, a scalable environment for verified translation2 
2 A verified translation is a translation along with a proof of correctness.
from Rocq3 
3 Formerly known as Coq.
to Lean. Point it at any Rocq source and it generates the correctness specification — a theorem that any valid translation must satisfy — then grades model-generated translations and proofs against it. The specification comes from the source code itself, so rocq-dove scales to arbitrary codebases without additional human effort.

Today we’re releasing lf-lean, a verified translation of all 1,276 statements4 
4 Each statement is a logical proposition or a claim that can be proven to be true.
in Logical Foundations5 
5 Logical Foundations is an interactive textbook covering functional programming, type theory, and formal program reasoning.
 [1]. Frontier AI models6 
6 We used a mixture of frontier models as AI agents, given that they have somewhat orthogonal competencies at software verification.
autonomously produced verified translations of 97% of the statements.7 
7 While all statements of Logical Foundations are likely in the training data, proving that a translation is correct is a different task than proving the original statement.
We solved 6 extreme-difficulty statements manually (~2 person-days), after which models completed the remaining 2.5%. For context, we estimate the full task would have taken 3 person-months for translation plus 2.5 person-years for verification if done entirely by humans.8
8 Translation estimates are based on industry SWE productivity data; verification estimates use the historical median of ~2,558 verified LoC/person-year from landmark projects. See Appendix B for details.

Two key world-view updates from lf-lean:

Verified software engineering can scale without marginal human oversight. rocq-dove automatically generated correctness specifications for the 1,276 translations in lf-lean. No human judgment was needed to define “correct” for each case. Combined with rich feedback from the proof assistant, this creates a dense reward signal that lets AI iterate toward correct solutions autonomously.

AI capabilities on software verification are advancing faster than expected. lf-lean is the first evaluation hard enough to show it. Compared to METR’s time horizon trend [2] on unverified software engineering, verified software engineering appears to be catching up.

### Task-Level Specification Generators

O(1) human oversight effort for O(n) task instances
Task-Level Specification Generator
define once
· · ·
A → A'
✓
B → B'
✓
C → C'
✓
N → N'
✓
FIGURE 2: Constant oversight for arbitrarily scaling codebases. Human oversight is O(1)—define the task-level specification generator once—while verified task completions scale to O(n).

The scaling problem with AI coding is that humans can only review so much. As models generate more code more quickly, human oversight becomes the bottleneck.

One response is to make review faster—better tooling, smarter sampling, and more efficient workflows. This can mitigate the immediate issue, but doesn’t change the fundamental scaling problem: a human must understand each codebase and write codebase-specific verification. Oversight effort remains linear: 
𝑂
(
𝑛
)
O(n) where 
𝑛
n is the number of tasks. This is akin to writing a formal specification for every codebase.

The other response is to make review amortizable. For certain task classes 
𝑇
T (e.g., translation, optimization, parallelization, refactoring), correctness can be defined generically, without reference to individual task details. A human reviews the specification generator for 
𝑇
T once; the system then automatically verifies any task instance. Human effort becomes 
𝑂
(
1
)
O(1) with respect to codebase count. Task-level specification involves defining a specification generator, which is a function that takes a particular instance of a task, or a description thereof, and outputs a specification for that specific instance.

When building a new toolchain, the ideal problem is useful, simple, and representative. We started with translation, which hits all three; there is real demand for porting codebases between languages [3], it is the simplest semantics-preserving transformation, and it is paradigmatic for the generalized challenge of software verification—establishing semantic equivalence. Semantic equivalence often looks the same regardless of the exact specification or implementation, and verified translation captures this core difficulty, making it an effective task for training on software verification.

### rocq-dove: A Task-Level Specification Generator for Translating from Rocq to Lean

We developed a prototype task-level specification generator for the task of verified software translation from Rocq to Lean. Unlike an unverified software translation which yields only a translated version of the code, a verified translation produces a (translation, proof) pair. The proof then serves as a guarantee that the translation is semantically equivalent to the source. Even if the translation is correct, the pair is rejected if the proof does not verify its correctness. In this section, we describe the environment setup used for every codebase and the details of how we built typewise isomorphism.

#### Environment

We describe the general environment for verified translation from Rocq to Lean.

VERIFICATION TRANSLATION ENVIRONMENT
SourceRocq
Spec
Thm: SrcRocq ≅ RoundTrip
Grader
TargetLean
ProofRocq
FIGURE 3: Pipeline structure for verified translation. The task-level specification generator is applied to the Rocq source and provided to the AI agent, which produces a Lean translation and Rocq proof. The grader validates the output above the trust boundary.

Specification Generation: rocq-dove derives a theorem statement 
Thm
Rocq
Thm
Rocq
	​

 directly from the Rocq source 
Src
Rocq
Src
Rocq
	​

. The theorem states that the translation is typewise isomorphic to the source; we describe nuances of the definition in the Typewise Isomorphism section.9
9 The theorem statement is the type of the (translation, proof) pair. The complicated control flow of having the round-trip compilation be part of the specification is a result of the fact that this is a dependent type. Specifically, it is known as a dependent sum type or 
Σ
Σ-type (which, confusingly, is identical to the cartesian product type when it is non-dependent). It is variously written as 
∑
𝑎
:
𝐴
𝐵
(
𝑎
)
∑
a:A
	​

B(a) or 
∑
(
𝑎
:
𝐴
)
.
𝐵
(
𝑎
)
∑(a:A).B(a) or 
(
𝑎
:
𝐴
)
×
𝐵
(
𝑎
)
(a:A)×B(a) or 
{
𝑎
:
𝐴
 
∣
 
𝐵
(
𝑎
)
}
{a:A ∣ B(a)}. In our case, the translation 
Target
Lean
Target
Lean
	​

 is 
𝑎
a (of type 
𝐴
A), and the theorem statement 
Src
Rocq
≅
rocq-lean-import
(
Target
Lean
)
Src
Rocq
	​

≅rocq-lean-import(Target
Lean
	​

) is 
𝐵
(
𝑎
)
B(a).

Translation: The AI agent translates 
Src
Rocq
Src
Rocq
	​

 into 
Target
Lean
Target
Lean
	​

 using 
Thm
Thm as a guide.

Round-Trip Compilation: 
Target
Lean
Target
Lean
	​

 is compiled back into Rocq using rocq-lean-import10 
10 Lean’s compiled .olean files can be exported into a textual format with lean4export [5]. rocq-lean-import is a tool that parses this textual format and constructs equivalent definitions in Rocq, preserving the type structure and allowing Rocq to reason about Lean code. The reason we have a tool that directly translates from Lean to Rocq (lean4export + rocq-lean-import) and don’t have a tool in the other direction is a bit of a historical accident: Lean was designed to have a small core with a very powerful elaborator, while Rocq is more permissive in the sort of type theory it supports. As a result, the two most complicated features of type theory are explicit and simple in Lean but implemented in a more complex way in Rocq. (Lean elaborates recursive functions into eliminators and avoids universe polymorphism, while Rocq has a complicated guard checker for recursive functions and supports implicit universe polymorphism with cumulativity.)
 [4], yielding 
RoundTrip
Rocq
RoundTrip
Rocq
	​

. This step is necessary because the correctness specification 
Thm
Thm is stated as an equivalence between two Rocq terms.11
11 You might wonder why rocq-lean-import doesn’t trivialize the problem. The reason is that the slight differences between Lean and Rocq impose constraints on the translation that rule out a trivial text-to-text source mapping. These same differences also force the isomorphism proofs to reason about program structure recursively rather than syntactically, which is what turns a trivial-at-first-sight task into something that is actually representative of software verification.

Proof Generation: The AI agent constructs a proof 
Proof
Rocq
Proof
Rocq
	​

 of 
Thm
Thm demonstrating the equivalence 
Src
Rocq
≅
RoundTrip
Rocq
Src
Rocq
	​

≅RoundTrip
Rocq
	​

.

Grading: The rocq-dove grader checks that the proofs have three properties: (1) proofs are valid, (2) adhere to the specified theorem statements, and (3) avoid relying on additional unsupported assumptions.12 
12 Technically the grader also checks a fourth property that is usually not relevant but is sometimes essential: the Lean translation should not inconsistently fill in details that are deliberately held abstract in the Rocq source. As an example, if the Rocq source axiomatizes the real numbers and their properties, the AI should not be permitted to define the type of real numbers to be the empty set while still axiomatizing that the reals are a (nonempty) complete ordered field. If we allowed this, the AI could leverage the resulting contradiction to trivially prove all isomorphisms.
If checking fails, the agent iterates on the translation or the proof until it passes.

#### Typewise Isomorphism

Since Rocq and Lean differ slightly in behavior, we require a notion of “equivalence” that’s neither too strict nor too loose. We cannot use strict equality, as writing the same source code for a datatype definition in different files results in datatypes that are not technically “equal”. As such, we define typewise isomorphism as follows:

##### DEALING WITH TYPES AND VALUES

For datatypes, the standard relaxation of equality13 
13 Note that here we mean the intensional propositional equality of type theory.
is isomorphism: 
𝐴
A and 
𝐵
B are isomorphic (
𝐴
≅
𝐵
A≅B) when we have functions 
{
to
:
𝐴
→
𝐵
}
{to:A→B} and 
{
from
:
𝐵
→
𝐴
}
{from:B→A} such that 
{
to
∘
from
=
id
}
{to∘from=id} and 
{
from
∘
to
=
id
}
{from∘to=id}.14 
14 Note that we are defining isomorphism like category theorists. All functions definable in type theory are structure-preserving.
We can then define equivalence (“valid translation”) for values via transport:

𝑎
≅
𝑏
:
=
iso.to
(
𝑎
)
=
𝑏
a≅b:=iso.to(a)=b

where 
𝑎
:
𝐴
a:A, 
𝑏
:
𝐵
b:B, and 
iso
:
𝐴
≅
𝐵
iso:A≅B.

##### THE PROBLEM WITH PROPOSITIONS

Unfortunately, this isn’t enough. Since isomorphism is defined as reversible mapping, all true propositions are isomorphic. For example, 
1
=
1
1=1 and 
2
=
2
2=2 are both true; in a proof-irrelevant setting like Lean, simply mapping any proof of one to any proof of the other yields an isomorphism. We would not want to say that “True” is a valid translation of “my C++ compiler is correct” just because both statements are provable.

##### DEALING WITH TYPE-LEVEL FUNCTIONS

We need to instead enforce that the types line up structurally, which we can do by relationally lifting isomorphism along type-level functions. For example, consider translation of a type-level function 
𝐹
:
Type
→
Type
→
Type
F:Type→Type→Type. Instead of saying that a valid translation of the type 
𝐹
(
𝐴
,
𝐵
)
F(A,B) is any type 
𝑋
X with 
𝐹
(
𝐴
,
𝐵
)
≅
𝑋
F(A,B)≅X, we say that a valid translation of 
𝐹
(
𝐴
,
𝐵
)
F(A,B) is any 
𝐹
′
(
𝐴
′
,
𝐵
′
)
F
′
(A
′
,B
′
) satisfying 
𝐴
≅
𝐴
′
A≅A
′
, 
𝐵
≅
𝐵
′
B≅B
′
, and for all 
𝐶
C, 
𝐶
′
C
′
, 
𝐷
D, and 
𝐷
′
D
′
,15
15 Note that arrows (
→
→) in type theory are always right associative; 
𝐴
→
𝐵
→
𝐶
A→B→C means 
𝐴
→
(
𝐵
→
𝐶
)
A→(B→C). This convention is the one which plays well with currying; 
(
𝐴
→
(
𝐵
→
𝐶
)
)
≅
(
(
𝐴
×
𝐵
)
→
𝐶
)
(A→(B→C))≅((A×B)→C).

(
𝐶
≅
𝐶
′
)
→
(
𝐷
≅
𝐷
′
)
→
(
𝐹
(
𝐶
,
𝐷
)
≅
𝐹
′
(
𝐶
′
,
𝐷
′
)
)
(C≅C
′
)→(D≅D
′
)→(F(C,D)≅F
′
(C
′
,D
′
))

##### DEALING WITH POLYMORPHIC FUNCTIONS

Sometimes, we must apply the appropriate kind of equivalence based on what the object in question is. For example, consider the function if_then_else_ : ∀ {ρ}, bool → ρ → ρ → ρ that returns its first or second argument of type ρ depending on whether its boolean argument is true or false. Then the relation if_then_else_ ≅ if_then_else_' would involve = if ρ is int, but would involve ≅ if ρ is Type instead.

##### PROP VS. SPROP AND UNIVERSES

Most projects in Rocq prove theorems whose types are Props, meaning that we cannot prove that all proofs of these theorems are equal. However, because Lean only contains proof-irrelevant propositions, the rocq-lean-importer imports Prop in Lean to SProp, which is like Prop, but with computational proof irrelevance. Luckily, axiomatizing Prop = SProp is consistent with software verification projects, and sufficient to deal with such issues. There are also subtleties around universe levels and cumulativity which we elide in this post.

### Making lf-lean

Loading Translation Explorer…
INTERACT WITH EXPLORER
FIGURE 4. Interactive translation explorer for Logical Foundations statements in Lean. Each node represents a theorem statement, colored by source module. Click any node to view its direct dependencies and dependents.

While there has been tremendous progress in AI theorem-proving focused on mathematics [6][7][8], our focus is on reasoning about the correctness of software, e.g., programs involving data structures, interpreters, and operational semantics. Software verification differs from formal mathematics in important ways: abstractions are more porous, requiring reasoning thoroughly about codebases with significantly more dependencies. The proof methods required are also different. Brute-force case analysis is more commonly used, and there is a much tighter tie between theorem statement, proof generation methodology, and proof. Yet precisely because verification has historically been so expensive, very few real-world projects have been verified—and correspondingly few benchmarks exist for evaluating AI capabilities in this domain.

The translation task of rocq-dove addresses this gap. Because it can generate correctness specifications from any Rocq source, it turns existing codebases into evaluation and training environments for AI software verification without additional human effort. We applied it to the 1,276 Rocq theorem statements from Logical Foundations16 
16 For theorems closed with Qed (rather than Defined), we include only the statements of theorems and not the proofs. This is safe because Rocq is set up so that changing the code between Proof. and Qed. cannot change the behavior of the rest of the codebase, with a couple of minor exceptions, of which universe constraints are the most significant. Program verification generally does not care about universe constraints beyond avoiding inconsistency.
 [1], an interactive textbook covering functional programming, type theory, and formal program reasoning. While textbook problems are not real-world software engineering, the textbook’s pedagogical progression—from simple definitions to deeply interconnected proofs—makes it a natural starting point for measuring how AI handles increasing complexity.

The statements in Logical Foundations are not standalone problems. The textbook comprises 17 modules forming a deep dependency graph:

Over 90% of statements depend on at least one earlier statement.
Dependency chains reach up to 61 total dependencies.

To our knowledge, this makes lf-lean the first AI software verification result that includes software with dependencies.

### Verified Translation at Scale

Without any human intervention, AI agents autonomously generated verified translations of 97% (1,237 / 1,276) of the theorem statements. The remaining 39 statements were blocked by just 6 “extreme” difficulty statements (0.5% of the total). These 6 required manual solving, taking approximately 15 hours of human effort. After being provided with those six solutions, models autonomously completed the remaining 33 statements, achieving 100% coverage of the benchmark.

To put this in perspective: we estimate that manually translating Logical Foundations would have taken 3 person-months, and formally proving the correctness of those translations would have taken an additional 2.5 person-years. Instead, in this workflow, the human effort required was ~15 hours—an over 350× speedup on verification effort alone. We annotated each statement by difficulty based on inference compute required; LoC is the strongest predictor, with a sharp cliff at 17+ LoC where hard and extreme problems dominate (see Appendix E).

To situate these results in the broader trajectory of AI software engineering, we adapt METR’s Time Horizon framework, which tracks task complexity with how long it would take a human to complete the task.

Loading chart...
FIGURE 1. Closing the Gap Between Verified and Unverified Software Engineering. Adapted from METR's Time Horizon plot, including software verification benchmarks where AIs write code and then prove it correct. We plot only the time horizon for implementation (not verification). lf-lean gives us our first measurement of where verified software engineering capability actually is, and the early signal is surprisingly encouraging.

In Figure 1, circles represent AI model releases evaluated on unverified software engineering tasks (METR’s time horizon methodology), while diamonds represent software verification benchmarks where AIs must both implement and formally prove correctness. We include AlphaVerus [13], FVAPPS [14], VerinaBench [15], and lf-lean, which are benchmarks where AIs succeed at not just program implementation, but also software verification.

Note that the plot indicates the time horizon for just the program implementation component, rather than both implementation and translation, as we want a direct comparison of the human labor that can be automated. To approximate their respective time horizons, we conducted human baseline tests on the hardest solved problems of each of the formal verification projects.19 
19 We proxied difficulty for each project via annotations from the authors of FVAPPS and VerinaBench, lines of code, and our own best judgment.
We note that the comparison of verified engineering is still a slight overestimate w.r.t. feasibility given that humans are slower at programming in languages amenable to verification.

### Conclusion

Conventional wisdom is that software verification is infeasible. But infeasible has always meant too expensive, not impossible. The cost is measured in LoC: verification artifacts—specifications, proofs, and auxiliary infrastructure—typically dwarf the implementation itself by almost an order of magnitude. Across landmark projects from seL4 [9] to CompCert [10], the median productivity is roughly 2,558 verified LoC per person-year (Appendix B), and our own translation required approximately 215k lines of isomorphism proofs to verify the translation of 6k lines of Rocq statements into 25k lines of Lean (Appendix A). Verification has never failed because it is conceptually hard; it has failed because it multiplies the volume of code that humans must write and maintain.

We are now entering a regime with a new calculus of feasibility. LoC generated are becoming effectively free, while human review is the bottleneck. In this regime, verified software engineering may actually be more scalable than unverified software engineering, because the oversight itself is automated. Models are not yet good enough at verification to fully realize this vision. But lf-lean demonstrates that the gap is closing.

The oversight benefit is realizable by scaling RL on software verification. Most RL environments for code generation rely on programmatic rewards or model-grading. Programmatically written unit tests provide sparse feedback, because test coverage isn’t meaningfully correlated with the number of bugs found (Appendix C).20 
20 After controlling for codebase length and complexity, test coverage has low to moderate correlation with the number of bugs found.
And model-graded rewards are not robust against goodharting or spurious correlations resulting in catastrophic out-of-distribution generalization.

Given the appetite for scaling software complexity, the only scaling feedback on correctness leverages model capability. In rocq-dove, we leveraged model-generated proofs, guided by the rich feedback of proof assistants. By building a task-level specification generator, we amortized the investment in the task specification, reusing the same environment for scalably many codebases. We are optimistic that this type of RL environment—dense signal, unbounded task complexity, scalable reuse—can drive rapid capability gains in verified software engineering.

### Appendix

#### A. lf-lean by the Numbers

Logical Foundations contains approximately 6k lines of Rocq statements. On average, each statement has 6.4 dependencies with a total of 24.8 LoC (61 dependencies with a total of 382 LoC at maximum). We translated this to approximately 25k lines of Lean code21 
21 Our published dataset contains 59,868 lines of Lean spanning 3,018 total translations of 1,276 distinct statements, as well as 727,111 lines of Rocq (including 505k lines of proof) to prove said translations. Multiplying the total LoC by 1276/3018 yields a low estimate of 25k lines of Lean and 215k lines of Rocq proof that would result from deduplication (simpler questions are duplicated more often). We hypothesize that the 4× blowup results from two incentives in our translation process: (1) the model had an easier time regenerating rather than reusing standard library definitions, whose counts are not included in the LF source; and (2) the model was often incentivized to use longer names and more awkward constructions to exactly match with the Rocq source.
(≈ 3 person-months of work22 
22 ~3 person-months for translation (assuming 100 kLoC/person-year) plus ~2.5 person-years for verification (at the historical median of ~2,558 verified LoC/person-year). See Appendix B for the full derivation and caveats.
) and about 215k lines of Rocq isomorphism proofs (≈ 2.5 person-years of work). Our models produced 1.5M lines of Lean and 7M lines of Rocq proofs in the process of doing the translation.

Our environment, rocq-dove, ensures that all isomorphism proof tasks are essentially independent and parallelizable, having interdependencies only through the constraints imposed on the Lean translation. As a result, while the time horizon on verified software engineering ranges from 5 hours (METR) to 3 person-months (lf-lean), the time horizon on the verification proofs themselves is best measured in years.

#### B. Human Productivity in Software Verification

To estimate how long the lf-lean project would have taken a human team, we need reliable baselines for two distinct activities: writing translation code and writing formal proofs of correctness.

Translation productivity. For the code-writing component (translating Rocq definitions and theorem statements into Lean), we draw on unverified software engineering productivity estimates. Published industry figures typically place productive output at 50–100 kLoC/person-year for a developer working in a familiar language and codebase (a range that likely already reflects AI-assisted workflows). We calibrated against internal time trials on lf-lean statements and cross-referenced with these published figures, adopting the upper end of the range (100 kLoC/year) to produce a conservative lower bound on human time. Since our Lean translation comprises approximately 25 kLoC, this yields an estimate of roughly 3 person-months for translation alone. We note this likely underestimates the true effort: Lean is less widely known than mainstream languages, the translation requires understanding both Rocq and Lean type theory, and the translator must make non-trivial design decisions about how to represent Rocq idioms in Lean.

Verification productivity. For the proof-writing component, no single industry benchmark exists, so we surveyed representative large-scale mechanized verification projects to establish a historical baseline. Projects were included if they:

reported non-trivial mechanized verification artifacts (e.g., in Rocq, Isabelle/HOL, F*, or Dafny);
provided sufficient quantitative data in peer-reviewed papers, technical reports, or authoritative project documentation; and
corresponded to a clearly identifiable verification effort rather than tooling-only or purely theoretical work.

Multiple entries for the same codebase (e.g., original vs. extended CompCert) were treated as distinct data points when reported separately in the literature.

Across these projects, we measured verified LoC per person-year—that is, how many LoC of implementation a team could formally verify per person-year of combined effort on code, specifications, and proofs. The resulting median is approximately 2,558 LoC/person-year, reflecting the PhD-level expertise and intensive manual effort traditionally required. Canonical examples include seL4 [9], the first formally verified OS microkernel, and CompCert [10], a verified optimizing C compiler (see Figure 6). We note that the surveyed projects vary in domain and proof assistant, introducing additional uncertainty into this median estimate.

#### C. Unit Testing Is Insufficient for Rigorous Analysis

Unit tests are generally insufficient for frontier software engineering tasks, which typically result in non-linear bug count growth in codebase size and complexity. Bugs often result from subtle / high-interaction causes, which can be challenging for unit tests to cover. Expanding test suite size is insufficient, as studies have found a low to moderate correlation between bugs found and code coverage with unit tests [16]. Additionally, after controlling for codebase size and complexity, there is no correlation between code coverage and bugs found [17].

TEST COVERAGE vs BUG DENSITY
0
0.5
1.0
1.5
2.0
2.5
3.0
BUGS / LoC (×10⁻³)
0%
20%
40%
60%
80%
100%
STATEMENT COVERAGE
ρ = 0.158, p = 0.117
τ = 0.105, p = 0.122
FIGURE 7: Test Coverage vs. Bug Density. Analysis of ~100 large, mature open-source Java systems shows unit-test coverage has no meaningful relationship with the number of bugs reported after release, even when controlling for LoC and complexity. High-coverage systems often still exhibit substantial defect counts, while lower-coverage systems are not consistently worse. (Kochhar et al. 2017)

More anecdotally, Google’s OSS-Fuzz [18] tool continuously tests popular and well-maintained open source libraries and has found thousands of bugs and vulnerabilities.

#### D. Compositional Verification

In a monolithic approach, verifying a program 
𝑃
P requires fitting the entire codebase into a single context and reasoning about it all at once. As program size grows, this becomes intractable: verification effort scales with total complexity and the required context exceeds any model’s window. We call this monolithic verification.

For programs with modular structure, correctness can be established piecewise. Decompose 
𝑃
P into components 
𝑐
1
,
𝑐
2
,
…
,
𝑐
𝑘
c
1
	​

,c
2
	​

,…,c
k
	​

 with explicit interfaces. Verify each 
𝑐
𝑖
c
i
	​

 independently; the proof assistant checks that interfaces between dependent components match exactly. If all components verify, the whole is correct by construction. This bounds verification context to 
𝑂
(
max
⁡
𝑖
∣
𝑐
𝑖
∣
)
O(max
i
	​

∣c
i
	​

∣) rather than 
𝑂
(
∣
𝑃
∣
)
O(∣P∣). We call this compositional verification. We move from verifying whole programs to verifying components against interfaces.

Classical heuristics for well-designed software map directly onto proof tractability. Let 
LoC
proof
(
𝑐
)
LoC
proof
	​

(c) denote lines of proof required for component 
𝑐
c:

Simplicity → low 
LoC
proof
(
𝑐
𝑖
)
LoC
proof
	​

(c
i
	​

) for each component
Low coupling → proofs for 
𝑐
𝑖
c
i
	​

 and 
𝑐
𝑗
c
j
	​

 proceed independently
High cohesion → unrelated functionality has disjoint proof obligations

In lf-lean, 90% of statements depend on at least one prior statement. Rather than requiring the model to verify the full dependency tree simultaneously, we provide previously verified dependencies as trusted interfaces. The task reduces to checking that the new component matches the existing interface, compositionally building toward the full solution.

#### E. Measuring Difficulty and Difficulty Annotations

While dependency count captures one axis of difficulty, Lines of Code (LoC) provides a more universal and fine-grained measure. LoC has many nice properties: it is objective, easy to measure, and strongly correlated with token count on model-generated code. Higher LoC problems consume the context window and introduce more opportunities for mistakes in the solution.

In our modular setup, we refine this to marginal LoC: the new code the model must understand and translate to solve a given statement, given that its dependencies are already verified.

MARGINAL LoC vs # DEPENDENCIES
0
10
20
30
40
50
60
MARGINAL LoC
0
10
20
30
40
50
60
70
# DEPENDENCIES
FIGURE 8: Marginal LoC vs. # Dependencies. Each bubble represents a unique (dependency count, LoC) pair; size and color intensity encode the number of statements at that point. The weak positive trend reflects that higher-dependency statements tend to be longer, but the wide vertical spread shows that LoC and dependency count capture largely independent axes of difficulty.

We did not run clean evaluations specifically for difficulty annotations. Instead, our easy, medium, hard, and extreme ratings are based on how much inference compute was necessary to solve each statement. Concretely, we considered (1) how many best-of-k runs were needed to obtain a successful verified translation, and (2) how many different evaluation setups we had to try before hitting these numbers. Extreme problems were solved by a human.

DIFFICULTY DISTRIBUTION BY MARGINAL LoC
EASY
MEDIUM
HARD
EXTREME
0%
25%
50%
75%
100%
% OF STATEMENTS
2–4
5
6
7
8–13
14–16
17–19
20+
MARGINAL LoC
FIGURE 9: Difficulty by marginal LoC. Percentage breakdown of difficulty levels within each marginal LoC bin. As marginal LoC increases, the proportion of easy problems decreases monotonically: 93% → 88% → 85% → 81% → 79% → 50% → 13% → 0%. The difficulty cliff is sharp at 17+ marginal LoC, where hard and extreme problems become dominant.

### Acknowledgements

We are grateful to Jake Mendel for encouraging us to work on hard problems.

This work builds on impressive projects and ideas. Gaëtan Gilbert made rocq-lean-import, and Benjamin Pierce wrote the Software Foundations textbooks to educate generations of PL students. Kaiyu Yang and Quinn Dougherty generously provided hard problems from VerinaBench and FVAPPS, respectively, for our time horizon baseline. Thomas Kwa helped us understand the METR result methodology.

### Authors

Vishesh Saraswat* Theorem, MARS, MATS
Jeffrey Chang* Theorem
Harshikaa Agrawal Theorem
Vaidehi Agarwalla Theorem
Robert Zhang Theorem
Twm Stone MARS
Jacob Green MARS
Shiki Vaahan MARS
Lawrence Chan METR
Rajashree Agrawal Theorem
Jason Gross Theorem

Vishesh and Jeffrey co-developed the AI agent harness; Vishesh contributed to the interactive visualizer, and Jeffrey contributed to the blog post. Harshikaa built infrastructure for analyzing agent performance and contributed to the AI agent harness. Vaidehi designed diagrams and collected data for the appendix baselines. Robert developed the human-generated solutions for extreme-difficulty statements, and developed the time horizon study. Twm, Shiki, and Jacob extracted the initial dataset of Rocq problems from the Software Foundations textbook. Lawrence advised on blog post writing and presentation of the results. Rajashree co-led the project, and developed the task-level specification generator framework and wrote the blog post. Jason led the project, and developed the specification generator and grader in rocq-dove.

### REFERENCES

[1]
Pierce, B. C. et al. (2024). Software Foundations, Volume 1: Logical Foundations . softwarefoundations.cis.upenn.edu
[2]
METR (2025). Measuring AI Ability to Complete Long Tasks . METR Blog
[3]
Fleishman, G. (2018). It's COBOL all the way down . Increment
[4]
Gilbert, G. (2025). rocq-lean-import: Import Lean exported files into Rocq . github.com/rocq-community/rocq-lean-import
[5]
Ullrich, S. et al. (2025). lean4export: Plain-text declaration export for Lean 4 . github.com/leanprover/lean4export
[6]
AlphaProof and AlphaGeometry Teams, Google DeepMind (2024). AI achieves silver-medal standard solving International Mathematical Olympiad problems . Google DeepMind Blog
[7]
Achim, T. et al. (2025). Aristotle: IMO-level Automated Theorem Proving . arXiv:2510.01346
[8]
AxiomMath (2025). AxiomProver at Putnam 2025 . github.com/AxiomMath/putnam2025
[9]
Klein, G. et al. (2009). seL4: Formal Verification of an OS Kernel . SOSP
[10]
Leroy, X. (2009). Formal verification of a realistic compiler . Communications of the ACM
[11]
Gu, R. et al. (2016). CertiKOS: An Extensible Architecture for Building Certified Concurrent OS Kernels . OSDI
[12]
Zinzindohoué, J. K. et al. (2017). HACL*: A Verified Modern Cryptographic Library . CCS
[13]
Aggarwal, P., Parno, B., & Welleck, S. (2025). AlphaVerus: Bootstrapping Formally Verified Code Generation through Self-Improving Translation and Treefinement . ICLR
[14]
Dougherty, Q. & Mehta, R. (2025). Proving the Coding Interview: A Benchmark for Formally Verified Code Generation . LLM4Code Workshop, ICSE
[15]
Sun, Y. et al. (2025). Verina: Benchmarking Verifiable Code Generation . arXiv:2505.23135
[16]
Inozemtseva, L. & Holmes, R. (2014). Coverage is not strongly correlated with test suite effectiveness . ICSE
[17]
Kochhar, P. S. et al. (2017). Practitioners' Expectations on Automated Fault Localization . ISSTA
[18]
Ding, Z. Y. & Le Goues, C. (2021). An Empirical Study of OSS-Fuzz Bugs . MSR
