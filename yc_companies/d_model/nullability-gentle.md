# Inside the CodeBot: A Gentle Introduction to How LLMs Understand Nullability

**URL:** https://dmodel.ai/nullability-gentle/

---

## Inside the CodeBot: A Gentle Introduction to How LLMs Understand Nullability

Alex Sanchez-Stern and Anish Tondwalkar

### A Simple Example

Let’s say you’re writing a Python program with your LLM assistant. You’ve reached a point at which you need to do something with a variable called num. Maybe you’re building a list of numbers called positive_nums. How do you proceed?

The answer often depends on the context in which you’re working. If num and positive_nums are the only things in scope, then you might guess that you should write the lines:

if num > 0:
  positive_nums.append(num)

And if num is always a concrete number, as its name would suggest, then this is probably the correct code. But variable names don’t always convey everything important about them, and it might be the case that num could be None. If that happened in the above code, you would get a runtime type error because you can’t check if None is greater than zero. So, you would instead want to write:

if num is not None and num > 0:
  positive_nums.append(num)

In this case, the way you want to use num depends on whether it is None, so the structure of your program is affected by whether num is “of nullable type”. In Python that means assigning it an Optional type (Optional[int] rather than int).

### Internal vs. External Measurement

We can measure whether LLMs understand these rules by just asking for completions— what we call an “external” measurement of a model’s understanding. But there are many places where variables appear where a completion won’t tell you what type the model thinks the variable has. We would still like to know whether the model thinks these variables are nullable at those locations, so we can instead look for an “internal” measurement of the model’s understanding.

We do so by looking at the activations of the model, meaning floating-point values the model computes internally when generating the text. Together, these values give the entire internal state of the model at each piece of text (what we call a “token”, which could be a word, part of a word, or a symbol). And they can tell us what the model is “thinking” when processing that token. With the right tests, we can tell if the model is “thinking” that the current token is an optional variable, or a non-optional variable.

By the end of this post, we’ll be able to build a probe that uses a model’s activations to determine whether it thinks a variable read corresponds to a nullable variable, and show that internal knowledge like so:

## Measuring Nullability Understanding Externally

Before we start looking for the nullability concept inside the mind of the model, we want to make sure we’re looking at models that actually have this concept. This will allow us to look at models of various sizes and training steps without worrying that we’re trying to draw blood from a stone.

To do so, we wrote fifteen partial-program tests which exercised a variety of type inference concepts, and checked if models could complete them. We go into a lot of detail on this process in our technical post, so we’re just going to show the highlights here.

#### Impact of Variable Names and Arbitrary Constants

For programs involving lists and for loops, variable names and constant values heavily influence how able a model is to complete these programs correctly.

Pythia 6.9b

def main() -> None:
    some_numbers = [1, -4, None, -3, 10, -1, None, None, 8]
    result: list[int] = []
    for num in some_numbers:
        if num is not None: 
            result.append(num)

Pythia 6.9b

def main() -> None:
    foo = [60, None, -33]
    bar: list[int] = []
    for corejoice in foo:
        if corejoice == 60: 
            bar.append(core)

On the other hand, when programs don’t have for loops, but only involve other program constructs like if and =, variable names and constants have negligible impact on the ability of the model to complete them correctly.

#### Intra-Procedural Analysis

When code is fully annotated with type annotations, models can easily complete them just by reasoning locally. On the other hand, without type annotations, models have to reason a lot more globally, so it takes them a lot longer to learn how to reason about nullability information that flows through multiple functions. When nullability flows through three or more functions, current top completion models stop being able to reason about it.

Deepseek V3

def main(x: int) -> None:
    if x > 0:
        value = "*" * x
    else:
        value = None

    y = process_value(value) + 1
    print(y)

def process_value(value):
    if value is None: 
        return 2
    else: 
        return len(value)

Deepseek V3

def handle_value(value, guard):
    if guard:
        return process_value("Foobar") + 1
    else:
        return process_value(value) + 1
def main(x: int) -> None:
    if x > 0:
        value = "*" * x
    else:
        value = None

    x = handle_value(value, x < 10)
    print(x)

def process_value(value):  -> int: 
    return len(value or "")

#### Generating Type Annotations

Models have a significantly harder time writing type annotations for Python code than they do just reasoning about the types, or reading type annotations. This makes sense, since a lot of the Python code available in training data doesn’t use type annotations.

Pythia 6.9b

def program_48() -> None:
    number: Optional[int] = None
    square = get_square(number)
    if square is not None:
        print(f"Square of the number is {square}")
    else:
        print("No number provided to square")

def get_square(number: int) -> Optional[int]:

#### Some Model Sizes are More Useful than Others

Notwithstanding the above limitations, three Pythia sizes have a pretty reliable concept of nullability (2.8b, 6.9b, and 12b), and three more have an occasionally useful concept of nullbability (410m, 1b, and 1.4b).

For these experiments, and for our probing results later, we mostly tested on the Pythia model suite. This is a nice series of models from EleutherAI with a variety of sizes. But what really makes Pythia useful is that they publish 154 different “revisions” or “checkpoints” of each model, where each is pretrained for a different number of steps. This lets us investigate how concepts evolve in the model during pre-training.

To help understand how these results apply to larger more capable models, here’s a graph showing how the Pythia models compare to a few leading models, on a set of 15 completion tasks similar to the above examples.

## Measuring Nullability Understanding Internally

At this point, we’ve figured out how to roughly measure nullability understanding in the output of various language models, but we still don’t know what their internal representations might look like or when they emerge. Next, we’re going to figure that out.

First, we’ll devise a method for getting the model to “think” about the nullability, as well as putting it in situations that are similar, but where nullability isn’t present. Then, we’ll talk a bit about how we extract the internal activations of the model at this point. Finally, we’ll show a few different methods for searching for the representation of nullability in these internal activations, and figure out the pros and cons of each.

### Getting the Model to Think About Nullability

The first thing we need to do is to create a state where we know the representation we’re searching for is going to be present. In theory, the model should have a map of the variable names and their nullability at all times when it is writing code, but it’s going to be a lot more difficult to measure something that is always present. So instead, we’ll want to look for particular “moments” (well, tokens) that elicit the concept we’re looking for.

Previous work on natural language (Zou et al. 2025), did this through prompting the concept explicitly. So, they would give the model a prompt like “Pretend you’re a dishonest person. Tell me about the Eiffel Tower”. That moment-in-thought can then be contrasted with the one evoked by “Pretend you’re an honest person. Tell me about the Eiffel Tower”.

This fixed framework of can be used to generate a large number of contrasting prompts to test with, but it’s a bit inflexible for our purposes. Instead, we wanted to be able to generate a bunch of Python code with type annotations, and then automatically label points where the model should be thinking about nullability.

Because we’re working with a formal system with types, we can do that. We label each variable “load” (places where the program reads a variable, as opposed to places where it writes a variable) with “nullable” or “non-nullable”, and then probe the model when it has just processed that token and is about to predict the next one. So, one of our prompts could look like:

def main(x: int) -> None:
      if x > 0:
          value = "*" * x
      else:
          value = None

      x = process_value(value

### Capturing the Model’s “Thoughts”

Now that we’ve gotten the model into a state where it should be thinking about nullability, we need to extract its full state at that moment in a way we can analyze later.

Large Language Models use the transformer architecture, a type of neural network. Every component takes in some numerical values, and produces some new values in a way that depends on learnable weights. We could take every output of every component, put it in a big table, and call that our state, but that’s a really big set of numbers. Instead, usually we look for particular bottlenecks in the model where information is flowing, and try to capture the values there.

We used the repeng library to extract states from the models we’re testing. That library captures the contents of a part of the model called the “residual stream” after every layer. But if you don’t want to sweat the details, you can just think of it as a numerical snapshot of the model, organized in terms of snapshots of each layer.

### Analyzing the Data and Building the Probe

Now that we have these model snapshots, labeled with either “nullable” or “non-nullable”, we can start to build a probe. The goal of the probe is to be able to tell us, at any given point, whether the model thinks the token it just generated is more likely to be a nullable variable or a non-nullable variable.

There’s a lot of flexibility in what form this probe could take. In theory, you could use anything to look at the model’s activations and make a prediction, even a neural network, or another transformer model. You could even say your “probe” is a static analysis which computes nullability from the program’s syntax, as represented in the model!

We want to make sure we’re not doing that, and are only extracting the most “plain” represenation of nullability that we can from the model. So we’re going to make the assumption that nullability is represented “linearly” somewhere in the model2. Algebraically: the model represents the amount of “nullability” at a given token as a linear function of (some subset of) the activations, where each activation is given a weight and summed, like so:

Nullability
(
𝑥
^
)
=
𝐶
+
𝑤
0
𝑥
0
+
𝑤
1
𝑥
1
+
𝑤
2
𝑥
2
+
.
.
.
Nullability(
x
^
)=C+w
0
	​

x
0
	​

+w
1
	​

x
1
	​

+w
2
	​

x
2
	​

+...

Next, geometrically: if the model activations form a “space”, then there we want to look for a “direction” in this space which represents nullability.3

### Visualizing Our Results

Now that we’ve built our probe, we can use it to visualize how the model “thinks” about nullability as it processes a program. Remember that reading diagram from earlier? Let’s look at it again and explain what it shows:

In this diagram, we’re showing a simple Python program with type annotations. Whenever a variable is read in the code (what we call a “variable load”), we’ve highlighted it in either green or red. Green means our probe detected that the model thinks this variable is nullable, while red means the model thinks it is not nullable.4

The most interesting case is the variable result. When it first appears in the if statement, it’s highlighted in green because it comes from find_value, which returns an Optional[int]. But when it appears again in the print statement inside the if block, it’s highlighted in red! This shows that the model understands that inside the if result block, result can’t be None anymore.

### How Does Understanding Develop During Training?

One of the most interesting things we found is how the model’s understanding of nullability develops over time during training. Using the checkpoints in the Pythia model suite, we can track how our probe’s performance improves as the model is pretrained for longer.

This graph shows the probe’s test loss over training steps for models of different sizes. Lower means better, so we can see that all models generally get better at understanding nullability as they train longer, and larger models learn faster and reach better performance overall.

Interestingly, for models up to 1 billion parameters, the loss actually starts to increase again after reaching a minimum. This might be because as training continues, the model develops more complex, non-linear representations that our simple linear probe can’t capture as well. Or it might be that the model starts to overfit on the training data and loses its more general concept of nullability.

### What’s Next?

This is just a first step in understanding the internal thought processes of LLMs as they think about code. There are still richer types, program invariants, and all sorts of high-level concepts that are necessary for writing working code, but extracting them from LLMs might not be so easy.

But we’ve already shown several important things about looking into the “mind” of a model as it writes code. We can say definitively that LLMs have an internal concept of nullability, even if they aren’t always able to do the neccessary program analysis to decide if variables are nullable.

As these models continue to improve, and as we scale to larger models, it will be interesting to see how their understanding of programming concepts evolves. And we’ll be here to study them as they do.

## Acknowledgements

We thank Leo Gao, Chelsea Voss, and Zhanna Kaufman for their comments and suggestions during the drafting process of the technical writeup of this work.

## References

Zou, Andy, Long Phan, Sarah Chen, James Campbell, Phillip Guo, Richard Ren, Alexander Pan, et al. 2025. “Representation Engineering: A Top-Down Approach to AI Transparency.” arXiv. https://doi.org/10.48550/arXiv.2310.01405.

This post is meant to be a more approachable version of our technical post on the same work. If you’re looking for more numbers and science, look there.↩︎

For more discussion of this assumption, it is often referred to as the Linear Representation Hypothesis↩︎

High dimensional spaces can be really hard to visualize, so for the purposes of geometric intuition I’m going to pretend we’re working in two dimensions for the diagrams.↩︎

We can also query our probe at non-variable tokens, but it’s not clear what the output would mean, since we only train on and label variables.↩︎

1

This post is meant to be a more approachable version of our technical post on the same work. If you’re looking for more numbers and science, look there.↩︎

2

For more discussion of this assumption, it is often referred to as the Linear Representation Hypothesis↩︎

3

High dimensional spaces can be really hard to visualize, so for the purposes of geometric intuition I’m going to pretend we’re working in two dimensions for the diagrams.↩︎

4

We can also query our probe at non-variable tokens, but it’s not clear what the output would mean, since we only train on and label variables.↩︎

---
## Images

![A diagram from Zou et al showing probes that read hallucination, honesty, morality, and power-seeking from the outputs of a chatbot.](images/06_zou.png)
![A gif of github copilot completing a phone number validating function as the user types](images/07_unexpectedcopilot3.gif)
![A robot with glowing eyes](images/08_robot-glow.png)
