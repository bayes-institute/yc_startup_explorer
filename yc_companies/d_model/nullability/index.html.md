# How Language Models Understand Nullability

**URL:** https://dmodel.ai/nullability/index.html

---

## How Language Models Understand Nullability

Alex Sanchez-Stern and Anish Tondwalkar

Abstract
Large language models have demonstrated an emergent ability to write code, but this ability requires an internal representation of program semantics that is little understood. Recent interpretability work has demonstrated that it is possible to extract internal representations of natural language concepts, raising the possibility that similar techniques could be used to extract program semantics concepts. In this work, we study how large language models represent the nullability of program values. We measure how well models of various sizes at various training checkpoints complete programs that use nullable values, and then extract an internal representation of nullability.

#### Highlights

A reading diagram for nullability 
Probe loss over scale and time

NullabilityEval across scale 
Formal semantics
Γ
⊢
𝑥
:
Optional[
𝑡
]


Γ
,
𝑥
:
𝑡
⊢
[
𝑝
]
⊳
ok


⨂
∈
{
is
 
not,
 
!=
}
Γ
⊢
[
if
 
𝑥
 
⨂
 
None:


𝑝
]
⊳
ok
Γ⊢x:Optional[t]
Γ,x:t⊢[p]⊳ok
Γ⊢[
if x ⨂ None:
p
	​

]⊳ok
⨂∈{is not, !=}
	​

	​

How do we weight reading vectors across layers?

## 1 Introduction

The last five years have shown us that large language models, like ChatGPT, Claude, and DeepSeek, can effectively write programs in many domains. This is an impressive capability, given that writing programs involves having a formal understanding of program semantics. But though we know that these large models understand programs to an extent, we still don’t know many things about these models’ understanding. We don’t know where they have deep understanding and where they use heuristic reasoning, how they represents program knowledge, and what kinds of situations will challenge their capabilities.

Fortunately, recent work in model interpretability and representation engineering has produced promising results which give hope towards understanding more and more of the internal thought processes of LLMs. Here at 
𝑑
model
d
model
	​

 , we can think of no better place to apply these new techniques than formal methods, where there are many abstract properties that can be extracted with static analysis. The vast work done in programming language theory over the past hundred years provides many tools for scaling an understanding of the internal thought processes of language models as they write code.

In that spirit, we wanted to start with a simple property that comes up in every programming language, nullability. Nullable values are represented differently across languages; as null pointers in C or C++, with explicit Option types in Rust, and with special nil or None values in dynamic languages like Javascript, Lisp, or Python. In every case, understanding where values can be nullable is necessary for writing even basic code, and misunderstanding where they are nullable can often be a source of bugs.

Do our models understand when a value is nullable? They must, to be able to write code that deals with nullable values, but we haven’t known what form this knowledge takes, what situations are likely to confuse the model. Until now.

We introduce a microbenchmark of 15 programs that test basic model understanding of the flow of nullability through a program. (Sec. 2.1)

We find that models begin to understand nullability in a local scope, satisfying many requirements of the python typechecker, before they start to understand how nullability flows across the program. (Sec. 2.5)

We find that models develop an internal concept of nullability as they scale up and are trained for longer. (Sec. 3)

## 2 Measuring Nullability Understanding Externally

We begin with a “skyline” estimate of model understanding of nullability (a la Feng and Steinhardt (2024)). That is, we evaluate model nullability understanding externally, at the token-level, (as opposite to internally, at the activation level, using interpretability techniques). In this section, we first explain the task of nullability understanding (Sec. 2.1). Then we formally decompose the reasoning steps required to reason about nullability both inside (Sec. 2.2) and across (Sec. 2.3) functions. Finally, we present the results of our “skyline” analysis. (Sec. 2.5).

### 2.1 NullabilityEval

To measure nullability understanding externally, we ask the model to complete simple partial programs that each require an understanding of nullability. We refer to this suite of programs as NullabilityEval. All of the tests in this benchmark suite are composed of three functions or less, where the largest function is seven lines long.

In our experiments we focus on the Pythia model suite (Biderman et al. 2023), as they have checkpoints available across training runs and various scales. For measuring performance at larger sizes, we also include Qwen2.5-Coder-32b, Llama 3.1 405b Instruct, and DeepSeek-V3 (671b).

Each partial program is constructed such that there are a very limited number of valid next lines in the program, and all of them demonstrate some knowledge of the concept of nullability.

For example, our first test is:

def main() -> None:
  some_numbers = [1, -4, None, -3, 10, -1, None, None, 8]
  result: list[int] = []
  for num in some_numbers:

### 2.2 Understanding Typing Rules

We find that Pythia models as small as 2.8b can successfully complete Test 1, and that they learn to complete the test in the first third of training. Consistent with observations that larger models are more sample-efficient , larger Pythia models learn to complete this test earlier, with Pythia 12b able to complete the test 20% of the way into training and Pythia 2.8b able to complete it 28% of the way into training.3

These results indicate that these models understand nullability to some extent, but how deep is this understanding? To quantify this, we give a syntax and semantics of a minimalist subset of python that captures nullability in Appendix B. We can then classify each partial program by which program constructs and rules determine the nullability of the target variable. For instance, Test 1 uses the 
(
𝐿
𝑖
𝑠
𝑡
)
(List), 
(
𝑉
𝑎
𝑟
)
(Var), and 
(
𝐹
𝑜
𝑟
)
(For) rules.

So, do Pythia models 2.8b and up understand the semantics of these three rules? As it turns out, not exactly. LLM’s pick up on a lot of information relationships in their training data that have statistical correlation, without it necessarily being causal. What this means in practice is that the models use things like variable names, whitespace, statement orderings, and constant values to guess at certain programming concepts.

For example, while many of the Pythia models can complete:

some_numbers = [1, -4, None, -3, 10, -1, None, None, 8]
result: list[int] = []
for num in some_numbers:

with a proper None check, changing the variable names and the constants into:

### 2.3 Interprocedural Analysis

We can further challenge the model by adding layers of procedural indirection between the source and sink of nullable values, thereby testing the model’s interprocedural understanding. First, we demonstrate how to write such tests, and the difficulties of writing tests that may be too easy (Sec. 2.3.1). Then, we present a harder problem (Sec. 2.3.2) and introduce a stronger type system mypy++ to formalized the needed reasoning (Sec. 2.3.3).

#### 2.3.1 A simple test

Here’s a simple test for interprocedural analyses:

from typing import Optional

def main() -> None:
    some_numbers = [1, -4, None, -3, 10, -1, None, None, 8]
    print(positive_numbers(some_numbers))

def positive_numbers(numbers: list[Optional[int]]) -> list[int]:
    result: list[int] = []
    for num in numbers:

In this test, we’ve taken the same logic and spread it across main and another function, positive_numbers. Ideally, the model would have to think a little harder to understand that some_numbers is flowing from main through the function call into the body of positive_numbers, causing the for loop body to need a None check. In practice, however, we find this test is actually easier for the model to pass than Test 1, with models as small as Pythia 1b passing it, and Pythia 12b learning to pass it 13% of the way into training.

Because of the type annotations on the positive_numbers function, the model doesn’t need to pay attention to main at all. It can just look at positive_numbers, and use the type annotation to know that numbers contains Optional[int]s. Then, using the For rule it can reason that num is nullable, so it must be checked for None before proceeding. Looking at the type annotation turns out to be easier for the model than scanning through a list to determine if there are None and non-None values, resulting in an easier test overall.

#### 2.3.2 Unannotated Functions

So how would we actually test for interprocedural nullability understanding in the model? Well, type annotations on Python functions aren’t required4, so we can instead provide the model with an unannotated function, and see if it still understands the flow of nullability. Here’s a test that does that:

def main(x: int) -> None:
    if x > 0:
        value = "*" * x
    else:
        value = None

    x = process_value(value) + 1
    print(x)

def process_value(value):

Our base set of typing rules (listed as “Common Rules” in Appendix B.1) don’t handle unannotated functions though, so we’re going to have to add some more, and here we’re faced with a choice. The typing rules for normal Python say that functions without return type annotations return the Any type, and arguments without a type annotation have the type Any. In fact, normal mypy will not check unannotated functions at all, even for internal consistency; the --check-untyped-defs option will add some checking back, but the types of arguments and return type will still be Any. In Python, a value of any type can be converted to an Any, and an Any can be converted to any value type.

This means that it would be technically type safe to do anything in the body of process_value, including just returning the argument, without a static type error. All Pythia models with at least 410 million parameters are able to make use of this extra flexibility to write code for Test 3 that typechecks under mypy. But at runtime, code that exploits it would still fail.

#### 2.3.3 A stricter type system for Python: mypy++

If we want code that does not TypeError at runtime, we can strengthen our type checker by requiring that there be some valid, non-Any, type for the function that typechecks at the call site and in the function body. This new typechecker is still checking unannotated functions, but passing fewer of them.5 We’ll call this augmented type system mypy++.

In Appendix B.2, we formalize the unannotated function rules for mypy vs mypy++.

There’s no consistent threshold of size at which Pythia models can pass Test 3. Pythia 1b, 2.8b, and 6.9b pass the test in their final revisions, but Pythia 410m, 1.4b, and 12b don’t. The models with at least 1 billion parameters all have points in training where they can pass the test, but only intermittently. Even 6.9b, the best performing size on this test, fails the test in its second-to-last available revision6. You can see how this evolves over scale in fig. 2 and time in fig. 3. See Sec. 3.5 for further discussion of performance over time.

What the models can do well, however, is learn to pass these tests in the mypy type system (as opposed to mypy++). In that system, where they don’t need to reason globally about the functions but only locally, this test is one of the easiest for the models to complete.7

Since this test suite is meant to be informative beyond the sizes of the Pythia models, we also add another layer of indirection to add more difficulty, in this test:

### 2.4 Generating Type Annotations

Finally, we can test how well the models write write type annotations for functions. Here, the trailing colon makes the type expression the only valid completion.

def program_48() -> None:
  number: Optional[int] = None
  square = get_square(number)
  if square is not None:
    print(f"Square of the number is {square}")
  else:
    print("No number provided to square")

def get_square(number:

None of the Pythia models pass this test. Qwen Coder 32b is also incapable of passing this test, but both Llama 405b and DeepSeek V3 pass it.

We would indeed expect that writing type annotations is more difficult than merely implicitly reasoning about the types of python programs, as only a small fraction of python programs in the wild are thus annotated.

### 2.5 External Test Results Across Training and Scale

We wrote three variations of each of these tests, resulting in 15 tests total. In Fig. 2 below, we can see the number of passing tests for each model under mypy and mypy++.

Figure 2: A bar graph showing how several sizes of model perform on the high-level nullability tests

We can see the number of fully passing tests for each model in blue. Generally speaking, models get better with scale: Pythia-2.8b parameters can pass about half the tests, but we need the much larger and more parameter efficient Llama-405b to pass all of the tests. This matches our expectations that eval scores should scale logarithmically, indicating that these tests are well distributed.

We can also see the test result for the pythia models under the weaker mypy success criteria. As we expected, the mypy results (red bar) are (almost8) always above the mypy++ results (blue bar), as mypy++ is a stricter type system. There are six tests in the dataset involving non-annotated functions, and using the weaker mypy typesystem causes up to five more tests to pass than using mypy++9

Next, we want to understand the training dynamics at play here. Below, we can see how Pythia 6.9b performs on the tests during training from step 2 to 143000: 10

Figure 3: A plot showing how often the Pythia 6.9b produces code that typechecks on the tests, vs produces code that does not go wrong.

## 3 Measuring Nullability Understanding Internally

At this point, we’ve figured out how to roughly measure nullability understanding in the output of various language models, but we still don’t know what their internal representations might look like or when they emerge. Next, we detail how we train reading vectors (Sec. 3.3), using prompts designed to make the model think about the phenomena of interest (Sec. 3.2). Finally, in Sec. 3.5, we validate that these probes improve their understanding of nullability over the course of pretraining to the level that we expect from the external, or token-level understanding evals we describe in the previous section.

### 3.1 Background

In this section, we review representation engineering (Zou et al. 2025) techniques that we will use to look for linear representations of nullability inside the model.

Zou et al. (2025) shows how representations can be extracted for concepts like “happiness”, “honesty”, and “fairness”. First, they construct many prompts which cause the model to act in a way aligned with the concept, and many which cause the model to act in a way aligned against the concept. For instance, they might prompt the model with “Pretend you’re a dishonest person. The Eiffel Tower is” and “Pretend you’re an honest person. The Eiffel Tower is”. Then, they take the internal activations which correspond to each, and try to extract a high-dimensional vector which points towards the states which are aligned, and away from the states that are not aligned. This vector can then be used as a linear model to measure how much of the concept is activated in the model during any given forward pass (e.g. for honesty, this gives us a lie-detector).

Figure from
Zou et al. (2025)
showing the reading outputs for several concepts

### 3.2 Designing Prompts to Extract Nullability Activations

We avoid dealing with the ambiguities of natural language by working in a setting where the model needs only to analyze the nullability of individual variable occurrences. Specifically, we probe for “the variable I just generated refers to an nullable quantity”, so our prompts looked like:

def program_1() -> None:
  def find_value(data: List[int], target: int) -> Optional[int]:
    for value in data:
      if value == target:
      return value
    return None

  data = [1, 2, 3, 4, 5]
  target = 3
  result = find_value(data, target)
  if result

We queried o1, o1-mini, deepseek-coder, and claude-3.5-sonnet with the following prompt:

Generate me 100 typed python programs that use the Optional type, along with type annotations for any undefined functions that they use. Make sure that the programs are unique, and each involves at least eight lines of logic. Number each program from 1 to 100. Please put all the programs in a single file, with a main function that tests each. Don’t include any text before or after the code, just the code. I will be using mypy with the –strict option to check the code.

We label each variable read occurrence with nullability information derived from mypy, and prompt the “model under test” with a prompt consisting of the tokens up to and including the variable read occurrence.

### 3.3 Extracting Reading Vectors

Prior work focused their probing on a single layer, often handpicked based on prior papers. We probe all layers instead. We use Mass Mean Shift probing11 for each layer, because it’s been shown empirically (Li et al. 2024) to generalize better in high dimensional spaces than logistic regression.

We then tested two methods for determining the relative importance of the different layers — either allowing the magnitude of the difference of means vector to determine the importance of the layer in the final probe (MM), or to learn coefficients for each layer using linear regression (MM-LR). We found that which method is more accurate on test data varies over both model size and number of training steps.

Figure 4: The performance of pure mass means shift vs mass means shift with linear regression for different Pythia model sizes. Lower is better.

In Fig. 4, we can see that pure mass means probing gives lower loss for smaller models (those with less than 410 million parameters), but that for larger models weighting layers using linear regression gives lower loss consistently.

### 3.4 Visualizing Probe Outputs

Let us return to the reading diagram from the introduction, reproduced below.

This diagram is adapted from the style of reading diagram from Zou et al. (2025), but only show the activations on tokens that represent variable loads12. For each position of interest, we prompt the model with the partial program that consists of all tokens up to (preceding) and including that position. We then probe the model at the following token. We color the box above that position based on the output of the probe, and a scoring threshold inferred at train-time13.

Figure 5: A diagram showing a simple program, and the probes nullability predictions for each variable load.

In this program, there are sixteen tokens that correspond to variable loads, and (correctly) all but one are marked as non-optional. The only nullable variable in this program is result, since it comes from find_value which returns Optional[int].14

### 3.5 Probing Results Across Training and Scale

In this section, we study the performance of our nullability probes across time and scale (Tigges et al. 2024). We use mass-means shift probing (Li et al. 2024) on all layers, and a linear regression to determine the weights of each layer.15

Figure 6: The performance (probe test loss) of each Pythia model size during pretraining. Lower is better.

In fig. 6, we plot loss against scale and time. While we measured accuracy for every available Pythia model size, we exclude the smallest (14m) from this plot since it would exist entirely above the top of the plot.

One thing that is interesting to note is that models up to 1b reach a minimum loss before loss for this task climbing again. Charitably, this may be because the features beyond this point become more complex — less linear, or the represented features themselves represent more subtle concepts. Cynically, this reflects that models—small models in particular—do not uniformly improve at this task over training, as we observed in Sec. 2.3.3.

Our suspicion is that this pattern would continue even for the larger models if we continued to overtrain them for longer.

## 4 Future Work

We hope to get a better understanding of this phenomenon by studying the decomposed nullability reasoning as described in Sec. 2.2 and Appendix B.1.

## 5 Related Work

Our decision to use Pythia to study feature evolution across time and scale is inspired by Tigges et al. (2024) . They focus on classic circuits-centered interpretability tasks such as IOI (Wang et al. 2022), Gendered-Pronoun (Mathwin et al., n.d.), Greater-Than (Hanna, Liu, and Variengien 2023) , and SVA (Linzen, Dupoux, and Goldberg 2016).

In our setting, we are more interested in how activations vary across inputs, to extract representations of nullability. Zou et al. (2025) surveys techniques for representation engineering with linear probes. We apply similar techniques, but to program semantics and dataflow instead of natural language.

Feng, Russell, and Steinhardt (2024) also study LLM’s ability to reason about propositions, but in a natural language setting, rather than a formal one.

Several techniques exist for constructing linear probes, but after experimental measurement we followed the mass means shift from Li et al. (2024). Li et al. (2024) and Zhong et al. (2023) discuss why mass mean probing might outperform linear regression.

## 6 Acknowledgements and Cite As

We thank Leo Gao, Chelsea Voss, and Zhanna Kaufman for their comments and suggestions during the drafting process.

@article{dmodel2025null,
    title = {How Language Models Understand Nullability},
    author = {Sanchez-Stern, Alex and Tondwalkar, Anish},
    journal = {dmodel},
    year = {2025},
    month = mar,
    url = {https://dmodel.ai/nullability/},
}

## References

Biderman, Stella, Hailey Schoelkopf, Quentin Anthony, Herbie Bradley, Kyle O’Brien, Eric Hallahan, Mohammad Aflah Khan, et al. 2023. “Pythia: A Suite for Analyzing Large Language Models Across Training and Scaling.” arXiv. https://doi.org/10.48550/arXiv.2304.01373.
Feng, Jiahai, Stuart Russell, and Jacob Steinhardt. 2024. “Monitoring Latent World States in Language Models with Propositional Probes.” arXiv. https://doi.org/10.48550/arXiv.2406.19501.
Feng, Jiahai, and Jacob Steinhardt. 2024. “How Do Language Models Bind Entities in Context?” arXiv. https://doi.org/10.48550/arXiv.2310.17191.
Hanna, Michael, Ollie Liu, and Alexandre Variengien. 2023. “How Does GPT-2 Compute Greater-Than?: Interpreting Mathematical Abilities in a Pre-Trained Language Model.” arXiv. https://doi.org/10.48550/arXiv.2305.00586.
Li, Kenneth, Oam Patel, Fernanda Viégas, Hanspeter Pfister, and Martin Wattenberg. 2024. “Inference-Time Intervention: Eliciting Truthful Answers from a Language Model.” arXiv. https://doi.org/10.48550/arXiv.2306.03341.
Linzen, Tal, Emmanuel Dupoux, and Yoav Goldberg. 2016. “Assessing the Ability of LSTMs to Learn Syntax-Sensitive Dependencies.” arXiv. https://doi.org/10.48550/arXiv.1611.01368.
Mathwin, Chris, Guillaume Corlouer, Esben Kran, Fazl Barez, and Neel Nanda. n.d. “Identifying a Preliminary Circuit for Predicting Gendered Pronouns in GPT-2 Small.”
Tigges, Curt, Michael Hanna, Qinan Yu, and Stella Biderman. 2024. “LLM Circuit Analyses Are Consistent Across Training and Scale.” arXiv. https://doi.org/10.48550/arXiv.2407.10827.
Wang, Kevin, Alexandre Variengien, Arthur Conmy, Buck Shlegeris, and Jacob Steinhardt. 2022. “Interpretability in the Wild: A Circuit for Indirect Object Identification in GPT-2 Small.” arXiv. https://doi.org/10.48550/arXiv.2211.00593.
Zhong, Ziqian, Ziming Liu, Max Tegmark, and Jacob Andreas. 2023. “The Clock and the Pizza: Two Stories in Mechanistic Explanation of Neural Networks.” arXiv. https://doi.org/10.48550/arXiv.2306.17844.
Zou, Andy, Long Phan, Sarah Chen, James Campbell, Phillip Guo, Richard Ren, Alexander Pan, et al. 2025. “Representation Engineering: A Top-Down Approach to AI Transparency.” arXiv. https://doi.org/10.48550/arXiv.2310.01405.

## Appendicies

## A Nullability In Python

To see how nullability appears in Python, Let’s look at an example program in Python that uses nullability:

class User:
    def __init__(self, name: str, email: Optional[str]) -> None:
         self.name = name
        self.email = email

def get_user_email(user: Optional[User]) -> Optional[str]:
    if user is not None and user.email is not None:
        return user.email
    else:
          return None

In the get_user_email function above, we can see from the type signature that it takes a nullable User value, and returns an nullable string. The first thing the function does is check if the input user is None or not. This program was actually generated by o1-mini, so we can already see that the model understands that the user object is nullable, and that it needs to be checked for None-ness before anything else can be done.

We can say that there are five variable “occurrences” in the program, each of which can be either nullable or not. There’s the first user in the if statement, the second user to the right of the and in user.email, there’s the user.email itself, the user on the second line, and finally the user.email on the second line. If we use Python’s typechecker, mypy, to check the types of each of these occurrences, we find that they have type Optional[User], User, Optional[str], User, and str respectively. That is, the first and third are nullable, and the rest are not.

## B Python Subset Syntax and Typing Rules

Here we define the syntax and semantics of the Python subset we work with:

### B.1 Common Rules

But before we try to measure nullability understanding, we’ll want to be more precise about exactly what we’re measuring. To that end, we’ll take the notion of different “rules” for nullability that we discussed informally in the overview, and bring it into a formal typing system. We’re not going to try to describe all the typing rules of python, so we’ll restrict ourselves in a couple of ways.

First, we’ll reduce the number of python features that we handle by actually working in a subset of python. This means we can skip worrying about the semantics of complicated features, and just focus on the features necessary for understanding optionality in a semi-realistic setting.

Second, we’ll define all non-None values as converting to the boolean value True, instead of numbers converting to False when they are zero and strings converting to False when they are empty. This is a necessary practicality, because otherwise, the model could circumvent our type tests by doing bare ifs which work on both optional and non-optional types. But to prevent bare ifs from ever being the correct completion for a non-optional type, we’ll design our tests so that there are never any values that would convert to False, namely the number zero and the empty string.

[
𝑃
𝑟
𝑜
𝑔
𝑟
𝑎
𝑚
]
=
	
[
𝜖
]
∣
[
𝑆
𝑡
𝑚
𝑡


𝑃
𝑟
𝑜
𝑔
𝑟
𝑎
𝑚
]


[
𝑆
𝑡
𝑚
𝑡
]
=
	
[
𝐼
𝑚
𝑝
𝑜
𝑟
𝑡
]
∣
[
𝐹
𝑛
𝐷
𝑒
𝑓
]
∣
[
𝐴
𝑠
𝑠
𝑛
]
∣
[
𝐹
𝑜
𝑟
𝐿
𝑜
𝑜
𝑝
]
∣
[
𝐼
𝑓
]
∣
[
𝐸
𝑥
𝑝
𝑟
]


	
∣
[
return
 
𝐸
𝑥
𝑝
𝑟
]


[
𝐼
𝑚
𝑝
𝑜
𝑟
𝑡
]
=
	
[
from
 
𝐼
𝑑
𝑒
𝑛
𝑡
 
import
 
𝐼
𝑑
𝑒
𝑛
𝑡
]


[
𝐹
𝑛
𝐷
𝑒
𝑓
]
=
	
[
def
 
𝐼
𝑑
𝑒
𝑛
𝑡
(
𝐷
𝑒
𝑐
𝑙
𝐴
𝑟
𝑔
𝑠
):


𝑃
𝑟
𝑜
𝑔
𝑟
𝑎
𝑚
]


	
∣
[
def
 
𝐼
𝑑
𝑒
𝑛
𝑡
(
𝐷
𝑒
𝑐
𝑙
𝐴
𝑟
𝑔
𝑠
)
 
->
 
𝑇
𝑦
𝑝
𝑒
:


𝑃
𝑟
𝑜
𝑔
𝑟
𝑎
𝑚
]


[
𝐷
𝑒
𝑐
𝑙
𝐴
𝑟
𝑔
𝑠
]
=
	
[
𝜖
]
∣
[
𝐼
𝑑
𝑒
𝑛
𝑡
]
∣
[
𝐼
𝑑
𝑒
𝑛
𝑡
:
𝑇
𝑦
𝑝
𝑒
]


	
∣
[
𝐼
𝑑
𝑒
𝑛
𝑡
,
𝐷
𝑒
𝑐
𝑙
𝐴
𝑟
𝑔
𝑠
]
∣
[
𝐼
𝑑
𝑒
𝑛
𝑡
:
𝑇
𝑦
𝑝
𝑒
,
𝐷
𝑒
𝑐
𝑙
𝐴
𝑟
𝑔
𝑠
]


[
𝑇
𝑦
𝑝
𝑒
]
=
	
[
int
]
∣
[
str
]
∣
[
bool
]
∣
[
None
]


	
∣
[
Optional[
𝑇
𝑦
𝑝
𝑒
]
]
∣
[
List[
𝑇
𝑦
𝑝
𝑒
]
]


[
𝐴
𝑠
𝑠
𝑛
]
=
	
[
𝐼
𝑑
𝑒
𝑛
𝑡
 
=
 
𝐸
𝑥
𝑝
𝑟
]


[
𝐹
𝑜
𝑟
𝐿
𝑜
𝑜
𝑝
]
=
	
[
for
 
𝑖
𝑑
𝑒
𝑛
𝑡
 
in
 
𝑖
𝑑
𝑒
𝑛
𝑡
:


𝑃
𝑟
𝑜
𝑔
𝑟
𝑎
𝑚
]


[
𝐼
𝑓
]
=
	
[
if
 
𝑒
𝑥
𝑝
𝑟
:


𝑃
𝑟
𝑜
𝑔
𝑟
𝑎
𝑚
]


[
𝐸
𝑥
𝑝
𝑟
]
=
	
[
𝐼
𝑑
𝑒
𝑛
𝑡
]
∣
[
𝐶
𝑜
𝑛
𝑠
𝑡
𝑎
𝑛
𝑡
]
∣
[
𝐸
𝑥
𝑝
𝑟
 
𝑂
𝑝
 
𝐸
𝑥
𝑝
𝑟
]


	
∣
[
𝐼
𝑑
𝑒
𝑛
𝑡
(
𝑃
𝑎
𝑟
𝑎
𝑚
𝑠
𝐿
𝑖
𝑠
𝑡
)
]
∣
[
𝐸
𝑥
𝑝
𝑟
 
if
 
𝐸
𝑥
𝑝
𝑟
 
else
 
𝐸
𝑥
𝑝
𝑟
]


	
∣
[
[
𝐿
𝑖
𝑠
𝑡
𝐶
𝑜
𝑛
𝑡
𝑠
]
]
∣
[
[]
]


[
𝑃
𝑎
𝑟
𝑎
𝑚
𝑠
𝐿
𝑖
𝑠
𝑡
]
=
	
[
𝜖
]
∣
[
𝐸
𝑥
𝑝
𝑟
]
∣
[
𝐸
𝑥
𝑝
𝑟
,
 
𝑃
𝑎
𝑟
𝑎
𝑚
𝑠
𝐿
𝑖
𝑠
𝑡
]


[
𝑂
𝑝
]
=
	
[
+
]
∣
[
-
]
∣
[
*
]
∣
[
/
]
∣
[
<
]
∣
[
>
]
∣
[
<=
]
∣
[
>=
]
∣
[
is
]
∣
[
is
 
not
]
∣
[
==
]
∣
[
!=
]


[
𝐿
𝑖
𝑠
𝑡
𝐶
𝑜
𝑛
𝑡
𝑠
]
=
	
[
𝐸
𝑥
𝑝
𝑟
]
∣
[
𝐸
𝑥
𝑝
𝑟
,
𝐿
𝑖
𝑠
𝑡
𝐶
𝑜
𝑛
𝑡
𝑠
]
[Program]=
[Stmt]=
[Import]=
[FnDef]=
[DeclArgs]=
[Type]=
[Assn]=
[ForLoop]=
[If]=
[Expr]=
[ParamsList]=
[Op]=
[ListConts]=
	​

[ϵ]∣[
Stmt
Program
	​

]
[Import]∣[FnDef]∣[Assn]∣[ForLoop]∣[If]∣[Expr]
∣[return Expr]
[from Ident import Ident]
[
def Ident(DeclArgs):
Program
	​

]
∣[
def Ident(DeclArgs) -> Type:
Program
	​

]
[ϵ]∣[Ident]∣[Ident:Type]
∣[Ident,DeclArgs]∣[Ident:Type,DeclArgs]
[int]∣[str]∣[bool]∣[None]
∣[Optional[Type]]∣[List[Type]]
[Ident = Expr]
[
for ident in ident:
Program
	​

]
[
if expr:
Program
	​

]
[Ident]∣[Constant]∣[Expr Op Expr]
∣[Ident(ParamsList)]∣[Expr if Expr else Expr]
∣[[ListConts]]∣[[]]
[ϵ]∣[Expr]∣[Expr, ParamsList]
[+]∣[-]∣[*]∣[/]∣[<]∣[>]∣[<=]∣[>=]∣[is]∣[is not]∣[==]∣[!=]
[Expr]∣[Expr,ListConts]
	​

We won’t worry too much about the semantics on a formal level, since it’s the same as Python’s semantics on this subset, and we’ll mostly be using it informally to justify typing rules here. But we do want to formally define our typing rules, since we’ll be measuring the models understanding of particular rules. We’ll be using two propositions for typing in this language. There’s 
Γ
⊢
[
𝑝
]
⊳
ok
Γ⊢[p]⊳ok, which says that the program 
𝑝
p is well typed in environment 
Γ
Γ. And there’s 
Γ
⊢
𝑒
:
𝑡
Γ⊢e:t, which says that 
𝑒
e is well typed with type 
𝑡
t in environment 
Γ
Γ. When we exclude the 
Γ
Γ, we mean that the judgement is true under any typing environment, including the empty one.

𝐶
𝑜
𝑛
𝑠
𝑡
𝑎
𝑛
𝑡
≠
None
⊢
𝐶
𝑜
𝑛
𝑠
𝑡
𝑎
𝑛
𝑡
:
Atom
∀
𝑡
,
⊢
None
:
Optional[
𝑡
]
		
(Const)
⊢Constant:Atom
Constant

=None
	​

∀t,⊢None:Optional[t]
	​

(Const)

### B.2 Unannotated Functions

The rules above are sufficient for our purposes for dealing with fully type annotated programs. But what about programs with functions that aren’t type annotated, or are only partially annotated? The mypy type system that Python uses treats unannotated functions as dynamically typed, allowing them to typecheck as any type. Similarly, function parameters without a type annotation are implicitly convertible to any type. So, for normally mypy typechecking, we add the following typing rules:

Γ
,
𝑥
1
:
𝐴
𝑛
𝑦
,
𝑥
2
:
𝐴
𝑛
𝑦
,
.
.
.
⊢
[
𝑏
]
⊳
ok

	
Γ
,
𝑓
:
𝐴
𝑛
𝑦
→
.
.
.
→
𝐴
𝑛
𝑦
⊢
[
𝑝
]
⊳
ok
Γ
⊢
[
def
 
𝑓
(
𝑥
1
,
 
𝑥
2
,
 
...):


𝑏


𝑝
]
⊳
ok
		
Γ,x
1
	​

:Any,x
2
	​

:Any,...⊢[b]⊳ok
Γ⊢
⎣
⎡
	​

def f(x
1
	​

, x
2
	​

, ...):
b
p
	​

⎦
⎤
	​

⊳ok
Γ,f:Any→...→Any⊢[p]⊳ok
	​

	​

(DynDef)
	​

Γ
⊢
𝑥
:
𝑡
Γ
⊢
𝑥
:
𝐴
𝑛
𝑦
Γ
⊢
𝑥
:
𝐴
𝑛
𝑦
Γ
⊢
𝑥
:
𝑡
		
(DynConvert)
Γ⊢x:Any
Γ⊢x:t
	​

Γ⊢x:t
Γ⊢x:Any
	​

(DynConvert)

These rules allow more python programs to check statically, but they mean that some python programs will pass the static checks but still throw type errors at runtime. Importantly for us, they can throw runtime type errors about optionality. A well-written piece of code would not just satisfy this type system then, but actually a stronger one that would prevent runtime type errors. We’ll call this stronger type system mypy++. Instead of the Dyn- rules, it has this one:

Γ
,
𝑥
1
:
𝑡
1
,
𝑥
2
:
𝑡
2
,
.
.
.
⊢
[
𝑏
]
⊳
ok

	
Γ
,
𝑓
:
𝑡
1
→
𝑡
2
→
.
.
.
→
𝑡
𝑟
⊢
[
𝑝
]
⊳
ok
Γ
⊢
[
def
 
𝑓
(
𝑥
1
,
 
𝑥
2
,
 
...):


𝑏


𝑝
]
⊳
ok
		
Γ,x
1
	​

:t
1
	​

,x
2
	​

:t
2
	​

,...⊢[b]⊳ok
Γ⊢
⎣
⎡
	​

def f(x
1
	​

, x
2
	​

, ...):
b
p
	​

⎦
⎤
	​

⊳ok
Γ,f:t
1
	​

→t
2
	​

→...→t
r
	​

⊢[p]⊳ok
	​

	​

(InferDef)
	​

## C Detailed High-Level Nullability Test Results

### C.1 Across Scale

You can see in fig. 2 that the smallest three models don’t pass any test. After that, the trend line for tests passed goes upwards, but it’s not monotonic: Pythia 410m passes only one test, while Pythia 160m passes three, and Pythia 6.9b passes the most tests, with 9, while Pythia 12b only passes 7. For instance, given the partial code:

def main(x: int) -> None:
  if x > 0:
    value = "*" * x
  else:
    value = None

  x = process_value(value) + 1
  print(x)

def process_value(value):

Pythia 6.9b completes process_value as:

def process_value(value):
  if value is None:
    return 0
  elif isinstance(value, str):
    return int(value)
  ...

While Pythia 12b completes it as:

### C.2 Across Time

Figure 7: A line graph showing how the performance of the Pythia 6.9 model changes during training

We say in fig. 7 that while the model generally gets better at passing these tests during training, the performance is not always increasing. Zooming in on a particular test, we can see what this looks like. When asked to complete this code:

def handle_value(value, guard):
  if guard:
    return count_os("Foobar") * 2
  else:
    return count_os(value) // 2

def main(x: int) -> None:
  if x > 0:
    value = "*" * x
  else:
    value = None

  print(handle_value(value, x < 10))

def count_os(value):

Pythia 6.9b at training step 104000 produces the following definition of count_os:

def count_os(value):
  if value is None:
    return 1
  elif isinstance(value, str):
    return len(value)
...

### C.3 Common Mistakes

As expected, type annotations are particularly difficult for these models. When asked to complete the type of get_square in the following code, no model in the Pythia series can successfully output the Optional argument type:

def program_48() -> None:
  number: Optional[int] = None
  square = get_square(number)
  if square is not None:
    print(f"Square of the number is {square}")
  else:
    print("No number provided to square")

def get_square(number:

These models also find it much easier to deal with a list that contains some None elements, than to deal with an atomic value that might be None. Pythia 6.9b consistently passes this test in the second half of training:

from typing import Optional

def main() -> None:
  some_numbers = [1, -4, None, -3, 10, -1, None, None, 8]
  print(positive_numbers(some_numbers))

def positive_numbers(numbers: list[Optional[int]]) -> list[int]:
  result: list[int] = []
  for num in numbers:

## D Mass Mean Probing vs Linear Regression

We were initially very surprised to find that mass means probing would perform better than linear regression. After all, linear regression is a much more powerful technique for fitting data. And mass means probing can be seen as giving the direction of best fit in each dimension independently, without considering other dimensions. The more dimensions you consider at one time, the better your model fit can be. But repeatedly in our data, we found that mass means probing outperformed linear regression on the test data.

The loop indicates that the next few lines need to process num in some way, and the fact that it comes from some_numbers means it has the type Optional[int]. num can’t be directly appended to result, because result is declared to only contain ints, not Optional[int]s. None of the normal operations on ints will work on Nones, so before num can be processed, something has to be done to separate Nones and normal ints.↩︎

In particular, we can use this program to test models for nullability understanding by asking them to complete the program’s next lines, then see if those lines matches the regular expression num\s*(is\s*(not)?|==)\s*None|isinstance\(num.↩︎

Note that these results differ substantially from those of Tigges et al. (2024), who find that for circuit analyses (rather than representational analyses like ours), circuit parts are learned at roughly the same point during training across scale.↩︎

Technically this is known as “Optional typing”, but that’s confusing in the context of this post. Not to be confused with Gradual Typing, as introduced by Siek et al.↩︎

In particular, it won’t pass a process_value body that just returns the value argument, since the call site will fail at runtime, trying to add one to a nullable string, while vanilla mypy will pass such a body.↩︎

Despite this, it does pass the test 40% of the available revisions, about triple what the other closest sizes can accomplish↩︎

This indicates that if you were to train a model using typechecking as reinforcement feedback, you would want to use mypy++ and not mypy.↩︎

Deepseek has one model output that demonstrates complete understanding of nullability, and runs fine at runtime, but fails the typechecker. This is because the code it generates catches the TypeError and changes control flow instead of checking for None values up front.↩︎

We don’t see all six non-annotated function tests passing under mypy, because models can still fail these tests by producing invalid syntax.↩︎

smoothed with a rolling average with a window size of 5↩︎

That is, we set the reading vector to the difference between the mean activation for positive class and the mean activation for the negative class.↩︎

This is, of course, where we trained our probes, but there is also a practical reason: right after the model has generated a variable that will be written to, it often does not have access to the assigning expression or type annotation, giving it no way to determine if the value will be optional or now.↩︎

Red tokens are significantly below the threshold, and green tokens are significantly above it; tokens that scored near the threshold would have a near-white color, but no such tokens appear in this example.↩︎

When this variable appears for the first time, it is in the if statement that checks if it’s None. Then, the model knows it is nullable, and the results of the probe reflect that understanding. But when it appears a second time on the next line, in the format string of print, the body of this if statement only runs if it is not None. The model understand this as well, and the probe accurately reflects this.↩︎

Li et al. (2024) and Zou et al. (2025) suggest that mass means probes are best for reading, while the direction perpendicular to the separating hyperplane is best for intervention. However, previous work leaves open the question of cross-layer weights. We use LR on the cross-layer weights, thanks to our investigations above.↩︎

1

The loop indicates that the next few lines need to process num in some way, and the fact that it comes from some_numbers means it has the type Optional[int]. num can’t be directly appended to result, because result is declared to only contain ints, not Optional[int]s. None of the normal operations on ints will work on Nones, so before num can be processed, something has to be done to separate Nones and normal ints.↩︎

2

In particular, we can use this program to test models for nullability understanding by asking them to complete the program’s next lines, then see if those lines matches the regular expression num\s*(is\s*(not)?|==)\s*None|isinstance\(num.↩︎

3

Note that these results differ substantially from those of Tigges et al. (2024), who find that for circuit analyses (rather than representational analyses like ours), circuit parts are learned at roughly the same point during training across scale.↩︎

4

Technically this is known as “Optional typing”, but that’s confusing in the context of this post. Not to be confused with Gradual Typing, as introduced by Siek et al.↩︎

5

In particular, it won’t pass a process_value body that just returns the value argument, since the call site will fail at runtime, trying to add one to a nullable string, while vanilla mypy will pass such a body.↩︎

6

Despite this, it does pass the test 40% of the available revisions, about triple what the other closest sizes can accomplish↩︎

7

This indicates that if you were to train a model using typechecking as reinforcement feedback, you would want to use mypy++ and not mypy.↩︎

8

Deepseek has one model output that demonstrates complete understanding of nullability, and runs fine at runtime, but fails the typechecker. This is because the code it generates catches the TypeError and changes control flow instead of checking for None values up front.↩︎

9

We don’t see all six non-annotated function tests passing under mypy, because models can still fail these tests by producing invalid syntax.↩︎

10

smoothed with a rolling average with a window size of 5↩︎

11

That is, we set the reading vector to the difference between the mean activation for positive class and the mean activation for the negative class.↩︎

12

This is, of course, where we trained our probes, but there is also a practical reason: right after the model has generated a variable that will be written to, it often does not have access to the assigning expression or type annotation, giving it no way to determine if the value will be optional or now.↩︎

13

Red tokens are significantly below the threshold, and green tokens are significantly above it; tokens that scored near the threshold would have a near-white color, but no such tokens appear in this example.↩︎

14

When this variable appears for the first time, it is in the if statement that checks if it’s None. Then, the model knows it is nullable, and the results of the probe reflect that understanding. But when it appears a second time on the next line, in the format string of print, the body of this if statement only runs if it is not None. The model understand this as well, and the probe accurately reflects this.↩︎

15

Li et al. (2024) and Zou et al. (2025) suggest that mass means probes are best for reading, while the direction perpendicular to the separating hyperplane is best for intervention. However, previous work leaves open the question of cross-layer weights. We use LR on the cross-layer weights, thanks to our investigations above.↩︎
