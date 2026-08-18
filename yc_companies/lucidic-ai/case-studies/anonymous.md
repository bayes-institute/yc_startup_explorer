# Multi-Agent Customer Support Optimization - Lucidic AI

**URL:** https://lucidic.ai/case-studies/anonymous/
**Description:** Through automated parameter optimization of a 116-parameter multi-agent customer support system, Lucidic achieved 92% accuracy—a 20% relative improvement over the baseline.

---

#### CONTENTS

.css-1iapwb6{display:-webkit-box;display:-webkit-flex;display:-ms-flexbox;display:flex;-webkit-align-items:stretch;-webkit-box-align:stretch;-ms-flex-align:stretch;align-items:stretch;-webkit-flex-direction:column;-ms-flex-direction:column;flex-direction:column;gap:var(--chakra-spacing-2);}

Summary
Background
Triage Agent
Q&A Agent - Planning Stage
Q&A Agent - Context Optimization
Account-Updating Agent
Complex Workflow Agent
Verification Agent
Results
Conclusion
Notes

## Multi-Agent Customer Support Optimization

.css-1w72uh9{font-size:var(--chakra-font-sizes-md);color:var(--chakra-colors-white);text-align:center;max-width:800px;margin-inline:auto;line-height:1.7;font-weight:500;}@media screen and (min-width: 48rem){.css-1w72uh9{font-size:var(--chakra-font-sizes-lg);}}

Through automated parameter optimization of a 116-parameter multi-agent customer support system, Lucidic achieved 92% accuracy—a 20% relative improvement over the baseline.

### 20% Gain

.css-1rmny2l{font-size:var(--chakra-font-sizes-sm);color:var(--chakra-colors-gray-300);font-weight:500;}@media screen and (min-width: 48rem){.css-1rmny2l{font-size:var(--chakra-font-sizes-md);}}

from 75% to 92% accuracy

### 116 Parameters

optimized across 5 agents

### Months → Weeks

vs traditional tuning

### Background

.css-13j37q6{margin-top:var(--chakra-spacing-6);}

A major client deployed a customer-support agent that handled three core tasks: answering account and policy questions, updating account information, and executing "complex, non-account related tasks". While the agent covered the intended workflows, its real-world performance did not meet internal quality expectations. On launch, the customer's satisfaction metric measured the agent at 50% accuracy.

Over the next 2–3 months, the engineering team made steady but manual improvements—rewriting prompts, restructuring context, refining tool descriptions, and adjusting agentic logic. These iterations brought the agent to the mid-60% range and eventually to ~75%, but further progress stalled. The system had become increasingly complex, and each adjustment introduced new regressions elsewhere. Existing tooling such as DSPy's prompt optimizer and reinforcement-learning approaches could not reliably automate improvements at this scale.

The organization needed a systematic way to optimize the entire agentic workflow and break past the plateau.

Goal

The objective was to apply our proprietary agentic training algorithm to the customer's existing multi-agent workflow and systematically improve its performance. Rather than relying on manual prompt tuning or incremental architectural tweaks, the aim was to automatically explore and optimize the agent's prompts, context, tools, and decision logic to break through the 75% plateau and deliver measurable, production-ready gains in accuracy, stability, and efficiency.

.css-15wk7lv{background:#000000;--bg-currentcolor:#000000;border-radius:16px;border:1px solid;border-color:rgba(255, 255, 255, 0.1);padding:var(--chakra-spacing-6);margin-top:var(--chakra-spacing-6);}@media screen and (min-width: 48rem){.css-15wk7lv{padding:var(--chakra-spacing-8);}}

Key Findings

Overall performance increased 75% to 92% on these real customer queries

The biggest gains came from stabilizing test cases, where accuracy on similar queries increased from 60% to 95%

Most importantly, the improvements reduced agentic non-determinism, making the system far more stable run-to-run and more reliable overall

Changing the model from everything being GPT-5 to a combination of GPT-5, Claude Sonnet 4.5, Claude Haiku 4.5, and Gemini 2.5 Flash with new prompts was a very big indicator

All prompts for different providers looked very different which means that there are pros and cons to prompt ordering + content

Token usage decreased by 20%, while accuracy went up due to context debloating

The trainable parameters of "layers" helped boost the performance for harder test cases

.css-9nhldo{background:#000000;--bg-currentcolor:#000000;border-left:4px solid;border-left-color:#363953;padding:var(--chakra-spacing-6);margin-top:var(--chakra-spacing-6);}@media screen and (min-width: 48rem){.css-9nhldo{padding:var(--chakra-spacing-8);}}

#### Goal

.css-1wm5nmk{font-size:var(--chakra-font-sizes-md);color:var(--chakra-colors-gray-300);line-height:1.8;}@media screen and (min-width: 48rem){.css-1wm5nmk{font-size:var(--chakra-font-sizes-lg);}}

The objective was to apply our proprietary agentic training algorithm to the customer's existing multi-agent workflow and systematically improve its performance. Rather than relying on manual prompt tuning or incremental architectural tweaks, the aim was to automatically explore and optimize the agent's prompts, context, tools, and decision logic to break through the 75% plateau and deliver measurable, production-ready gains in accuracy, stability, and efficiency.

#### Key Findings

.css-1ym5udh{display:-webkit-box;display:-webkit-flex;display:-ms-flexbox;display:flex;-webkit-align-items:stretch;-webkit-box-align:stretch;-ms-flex-align:stretch;align-items:stretch;-webkit-flex-direction:column;-ms-flex-direction:column;flex-direction:column;gap:var(--chakra-spacing-3);}

Overall performance increased 75% to 92% on these real customer queries

The biggest gains came from stabilizing test cases, where accuracy on similar queries increased from 60% to 95%

Most importantly, the improvements reduced agentic non-determinism, making the system far more stable run-to-run and more reliable overall

Changing the model from everything being GPT-5 to a combination of GPT-5, Claude Sonnet 4.5, Claude Haiku 4.5, and Gemini 2.5 Flash with new prompts was a very big indicator

All prompts for different providers looked very different which means that there are pros and cons to prompt ordering + content

Token usage decreased by 20%, while accuracy went up due to context debloating

The trainable parameters of "layers" helped boost the performance for harder test cases

##### Aside

#### Setup

.css-14lttiu{font-size:var(--chakra-font-sizes-md);color:var(--chakra-colors-gray-300);line-height:1.8;margin-bottom:var(--chakra-spacing-4);}@media screen and (min-width: 48rem){.css-14lttiu{font-size:var(--chakra-font-sizes-lg);}}

Before we made any changes, the customer's support agent followed a simple routing flow. A triage step would decide which of three sub-agents should handle an incoming request:

.css-186xeqb{display:-webkit-box;display:-webkit-flex;display:-ms-flexbox;display:flex;-webkit-align-items:stretch;-webkit-box-align:stretch;-ms-flex-align:stretch;align-items:stretch;-webkit-flex-direction:column;-ms-flex-direction:column;flex-direction:column;gap:var(--chakra-spacing-3);margin-bottom:var(--chakra-spacing-6);}

1.

A Q&A Agent that answered questions about a user's account, company policies, or general "why did this happen?" explanations.

2.

A Account-Management Agent that made updates to account-level fields like name, admin status, or billing information.

3.

A Action Agent that handled tasks outside the account itself—things like adding items to a cart, modifying product settings, or updating values on different parts of the platform.

.css-1k2nzvs{font-size:var(--chakra-font-sizes-md);color:var(--chakra-colors-gray-300);line-height:1.8;font-style:italic;}@media screen and (min-width: 48rem){.css-1k2nzvs{font-size:var(--chakra-font-sizes-lg);}}

On paper, this setup looks clean and easy to manage.

### Our Solution

.css-1mxrnup{font-size:var(--chakra-font-sizes-2xl);font-weight:500;color:var(--chakra-colors-white);margin-bottom:var(--chakra-spacing-8);letter-spacing:-0.02em;line-height:1.1;}@layer recipes{.css-1mxrnup{font-family:var(--chakra-fonts-heading);font-weight:var(--chakra-font-weights-semibold);font-size:var(--chakra-font-sizes-xl);line-height:1.875rem;}}@media screen and (min-width: 48rem){.css-1mxrnup{font-size:var(--chakra-font-sizes-3xl);}}@media screen and (min-width: 64rem){.css-1mxrnup{font-size:var(--chakra-font-sizes-4xl);}}

### Triage Agent

The triage agent's job was to decide what the user was actually asking for—answer a question, make an account change, take a product-level action, or split a multi-intent request. Even though this should have been one of the simpler parts of the system, about 3%–4% of the overall failures were coming from here.

.css-eoiiov{margin-bottom:var(--chakra-spacing-6);}

The First Issue

The first issue the training algorithm uncovered was that the prompt was carrying too much context through feature flags. These flags were meant to provide optional background information, but over time they had accumulated into a large block of text that was being injected into nearly every triage call. Most of it wasn't relevant to the user's latest message, and removing that extra context immediately made the classifier more focused and less distracted by unrelated details.

A Second Pattern

A second pattern emerged around the examples. There were simply too many, and the model had begun overfitting to specific phrasing. A request like "Change my shipping address and cancel the item I ordered today" should always count as multi-intent, but before optimization, this test bounced between three different labels across ten runs. Once the algorithm reduced the examples and rewrote the instructions to be more direct, these cases became consistent.

The Final Change

The final change came from model selection. After the prompt was trimmed down, the algorithm found that Gemini 2.5 Flash handled this shorter, cleaner structure far more reliably than the original GPT-5 setup. Once all three adjustments were applied, the triage agent stopped oscillating between classifications and this small but stubborn slice of error disappeared.

#### The First Issue

The first issue the training algorithm uncovered was that the prompt was carrying too much context through feature flags. These flags were meant to provide optional background information, but over time they had accumulated into a large block of text that was being injected into nearly every triage call. Most of it wasn't relevant to the user's latest message, and removing that extra context immediately made the classifier more focused and less distracted by unrelated details.

#### A Second Pattern

A second pattern emerged around the examples. There were simply too many, and the model had begun overfitting to specific phrasing. A request like "Change my shipping address and cancel the item I ordered today" should always count as multi-intent, but before optimization, this test bounced between three different labels across ten runs. Once the algorithm reduced the examples and rewrote the instructions to be more direct, these cases became consistent.

#### The Final Change

The final change came from model selection. After the prompt was trimmed down, the algorithm found that Gemini 2.5 Flash handled this shorter, cleaner structure far more reliably than the original GPT-5 setup. Once all three adjustments were applied, the triage agent stopped oscillating between classifications and this small but stubborn slice of error disappeared.

##### Takeaway

##### Note

### Q&A Agent - Planning Stage

Each of the three sub-agents followed the same workflow: a planning stage followed by an execution stage. For the Q&A agent, the planning step was especially important because it had to decide how to answer the user's question and which tools—sometimes several—to call along the way.

The Problem

The original planning prompt had grown extremely large. It was split into multiple sections—framing text, a long problem description, a planning overview, several "part A/B/C" blocks, examples, guardrails, and a long list of tools. On paper it looked structured, but in practice it forced the model to interpret too many instruction styles at once.

The Solution

When the training algorithm explored variations of this structure, it converged on a much simpler design. All of the framing and overview text was merged into one clear problem statement. About a third of the planning instructions were rewritten to be more direct, while the rest were kept as-is. This made it much easier for the model to understand what it needed to do without switching between multiple instruction formats.

Tool Descriptions

The most important change, however, was the tools. Almost every tool description needed to be rewritten. The Q&A agent frequently relies on tools to answer queries like:

"How many products have I bought that include warranty repairs?"

Questions like these require multiple tool calls, and if the planning prompt doesn't describe each tool clearly, the model ends up forming the right intent but choosing the wrong tool. This is exactly what we saw in testing—many failures weren't conceptual mistakes, they were tool-selection mistakes.

During ablation studies, this pattern became impossible to ignore. Whenever the algorithm experimented with prompt changes, the versions that improved accuracy almost always involved modified tool descriptions (there were 100s of tests, testing these changes). It was the strongest signal across the entire search. For this agent, tools weren't just helpful—they were the deciding factor in whether the plan made sense.

#### The Problem

The original planning prompt had grown extremely large. It was split into multiple sections—framing text, a long problem description, a planning overview, several "part A/B/C" blocks, examples, guardrails, and a long list of tools. On paper it looked structured, but in practice it forced the model to interpret too many instruction styles at once.

#### The Solution

When the training algorithm explored variations of this structure, it converged on a much simpler design. All of the framing and overview text was merged into one clear problem statement. About a third of the planning instructions were rewritten to be more direct, while the rest were kept as-is. This made it much easier for the model to understand what it needed to do without switching between multiple instruction formats.

#### Tool Descriptions

The most important change, however, was the tools. Almost every tool description needed to be rewritten. The Q&A agent frequently relies on tools to answer queries like:

.css-1gfm3k1{background:rgba(255, 255, 255, 0.03);--bg-currentcolor:rgba(255, 255, 255, 0.03);border-left:4px solid;border-left-color:#6B7280;padding:var(--chakra-spacing-4);margin-block:var(--chakra-spacing-4);border-radius:4px;}@media screen and (min-width: 48rem){.css-1gfm3k1{padding:var(--chakra-spacing-5);}}

"How many products have I bought that include warranty repairs?"

Questions like these require multiple tool calls, and if the planning prompt doesn't describe each tool clearly, the model ends up forming the right intent but choosing the wrong tool. This is exactly what we saw in testing—many failures weren't conceptual mistakes, they were tool-selection mistakes.

##### Takeaway

##### Note on Why This Matters

### Q&A Agent – Context Optimization

After the planning changes, the next meaningful improvement came from how the Q&A agent handled context. This agent answered questions about the user, their account, and the platform, and it relied heavily on the surrounding context to decide which tools to call and how to structure a response. The problem was that the agent's context window had grown into a giant bucket of information: product details, account metadata, common FAQ-style snippets, and various "just in case" fields. Everything was being passed into every query.

All of these pieces were controlled by feature flags, so the training algorithm could treat them as parameters and explore which context actually mattered. That's where things got interesting. Instead of leaving everything in the window, the algorithm learned a more adaptive pattern—something closer to lightweight RAG, but based on user intent rather than documents.

The idea was simple: only include the parts of context that were actually relevant to the question. For example:

.css-1cq660g{display:-webkit-box;display:-webkit-flex;display:-ms-flexbox;display:flex;-webkit-box-pack:center;-ms-flex-pack:center;-webkit-justify-content:center;justify-content:center;margin-block:var(--chakra-spacing-6);padding-bottom:var(--chakra-spacing-12);}

##### Before:

.css-135xstb{font-size:var(--chakra-font-sizes-sm);color:var(--chakra-colors-gray-300);line-height:1.8;margin-bottom:var(--chakra-spacing-3);}@media screen and (min-width: 48rem){.css-135xstb{font-size:var(--chakra-font-sizes-md);}}

The entire product catalog, release notes, specs, and user settings were always included.

.css-sx4jlb{background:rgba(255, 255, 255, 0.03);--bg-currentcolor:rgba(255, 255, 255, 0.03);border-left:4px solid;border-left-color:#6B7280;padding:var(--chakra-spacing-3);margin-block:var(--chakra-spacing-3);border-radius:4px;}@media screen and (min-width: 48rem){.css-sx4jlb{padding:var(--chakra-spacing-4);}}

User: "How does Product 1 work?"

.css-1euujld{font-size:var(--chakra-font-sizes-sm);color:var(--chakra-colors-gray-300);line-height:1.8;margin-top:var(--chakra-spacing-2);}@media screen and (min-width: 48rem){.css-1euujld{font-size:var(--chakra-font-sizes-md);}}

→ The model had to sift through everything.

##### After:

The algorithm learned to enable just the "New Product Releases" feature flag for this type of query, pulling in only the information connected to Product 1.

User: "How does Product 1 work?"

→ Only Product 1–related context appears.

##### Takeaway

### Account-Updating Agent

The biggest gains for this agent also came from rewriting the prompts and cleaning up the context window, but we've already covered how the algorithm handled those across the entire workflow. The more interesting part here was how the system learned to deal with the sheer number of tools involved in account updates.

This agent had to modify dozens of different account attributes—names, addresses, roles, preferences, notifications, billing details—and for this customer that meant working with over a hundred individual tools. Many of them overlapped in subtle ways. There were different tools for updating first names, legal names, display names, internal labels, and alternate contact fields. The intent was usually obvious, but the mapping from intent → tool was not.

The Problem

When the training algorithm began searching this space, it consistently ran into the same pattern: the model wasn't misinterpreting the user, it was simply choosing the wrong tool. With so many tools that sounded almost the same, the planning stage became unstable. The same test case might pick the right tool once, a near-duplicate tool the next time, and a completely unrelated tool if the context shifted slightly.

The Solution

To fix this, the system learned a layered tool-selection pattern. Instead of asking the model to pick directly from a list of 100+ tools, it first learned to classify the request into a tool group—things like "update_account_field," "update_contact_info," or "update_billing_info." After that, it made a second, much narrower decision inside the group. This two-step structure dramatically reduced tool confusion and gave the agent a stable way to navigate such a large tool surface. Here is a small example of this:

How It Emerged

This behavior emerged through clever use of feature flags. Each tool group, each tool description, and even parts of the planning instructions were parameterized as flags the algorithm could toggle on or off. As it ran thousands of trials, it learned which combinations produced the cleanest plans—effectively learning which grouping strategy worked best and which fields belonged together. Instead of hard-coding a taxonomy of tools, the system learned one by exploring these feature-flag parameters.

#### The Problem

When the training algorithm began searching this space, it consistently ran into the same pattern: the model wasn't misinterpreting the user, it was simply choosing the wrong tool. With so many tools that sounded almost the same, the planning stage became unstable. The same test case might pick the right tool once, a near-duplicate tool the next time, and a completely unrelated tool if the context shifted slightly.

#### The Solution

To fix this, the system learned a layered tool-selection pattern. Instead of asking the model to pick directly from a list of 100+ tools, it first learned to classify the request into a tool group—things like "update_account_field," "update_contact_info," or "update_billing_info." After that, it made a second, much narrower decision inside the group. This two-step structure dramatically reduced tool confusion and gave the agent a stable way to navigate such a large tool surface. Here is a small example of this:

#### How It Emerged

This behavior emerged through clever use of feature flags. Each tool group, each tool description, and even parts of the planning instructions were parameterized as flags the algorithm could toggle on or off. As it ran thousands of trials, it learned which combinations produced the cleanest plans—effectively learning which grouping strategy worked best and which fields belonged together. Instead of hard-coding a taxonomy of tools, the system learned one by exploring these feature-flag parameters.

#### Model Selection

Once the tool space was reorganized, the algorithm also found that Claude Sonnet 4.5 handled these structured decisions more reliably than the previous model. Sonnet's strong tool-use behavior and stepwise reasoning made it an ideal fit for this layered design.

##### Takeaway

### Complex Workflow Agent

The final agent in the system handled a different category of work: a small number of extremely long, multi-step workflows that touched many parts of the platform. These weren't simple updates or Q&A tasks—they were multi-stage processes with branching logic, dependencies, validations, and several tool calls that had to happen in the right order. Because of that, the prompts were large, the context was heavy, and the margin for instability was much higher.

After the first round of training, we saw a good improvement (+15%) from the usual fixes—cleaner prompts, slimmer context windows, and the right model choice—but it was clear that this agent still had structural issues. Some workflows were simply too complex to express cleanly in a single prompt. They required long sequences of reasoning that had to be consistent every time, not re-derived from scratch.

To address this, we introduced a new trainable parameter called "file". This gave the model a place to store persistent, structured behaviors—very similar to what Anthropic describes as skills. Instead of forcing the agent to reconstruct long decision paths each time, these complex workflows could be broken into reusable pieces and stored in "file".

Once "file" became part of the search space, the training algorithm began using it to build out these skills automatically. For example, consider a workflow like creating a proposal for adding a new item. This requires several sub-tasks:

.css-10b62st{display:-webkit-box;display:-webkit-flex;display:-ms-flexbox;display:flex;-webkit-align-items:stretch;-webkit-box-align:stretch;-ms-flex-align:stretch;align-items:stretch;-webkit-flex-direction:column;-ms-flex-direction:column;flex-direction:column;gap:var(--chakra-spacing-2);margin-left:var(--chakra-spacing-6);margin-block:var(--chakra-spacing-6);}

•

validating the item

•

adding it to a cart

•

continuing through checkout logic

•

checking for conflicts or missing data

•

formatting the final proposal

##### Takeaway

### Verification Agent

For this agent, the biggest gains still came from rewriting the prompts and cleaning up the context. But the next meaningful improvement came from restructuring the workflow itself. The original design tried to plan and execute in a single step, which overloaded the prompt and made the behavior unpredictable.

We split the workflow into two stages—first create the plan, then format and execute it—and treated that separation as a trainable parameter. Once the prompts were updated for each stage and the context was cleaned up, the agent became significantly more stable. Planning stopped bleeding into execution, execution stopped reinterpreting the plan, and the overall accuracy improved in a way the single-step workflow couldn't support.

### Results

To measure progress, we used three tiers of test cases—easy, medium, and hard—each evaluated with a reliability-focused method adapted from Sierra's Tau framework. Every test case was run 5 Tau passes with multiplicity 3, which allowed us to measure not just correctness but stability across repeated runs.

.css-71o9uk{display:-webkit-box;display:-webkit-flex;display:-ms-flexbox;display:flex;-webkit-align-items:stretch;-webkit-box-align:stretch;-ms-flex-align:stretch;align-items:stretch;-webkit-flex-direction:column;-ms-flex-direction:column;flex-direction:column;gap:var(--chakra-spacing-6);margin-block:var(--chakra-spacing-8);}

1. Non-Regression Tests

Before

~95%

After

~100%

These were the "must not break" scenarios.

2. Easy Test Cases ("Tau" Passes)

Before

~90%

After

~97%

50 cases × repeated Tau evaluations.

3. Medium Test Cases

Before

~82%

After

~95%

Another 50 cases, each with 15 total runs (5 Tau passes × 3 multiplicity).

4. Hard Test Cases

Before

~50%

After

~77%

These were structurally complex or required tools the customer didn't actually have.

.css-3pkvku{background:#000000;--bg-currentcolor:#000000;border-radius:12px;padding:var(--chakra-spacing-6);margin-top:var(--chakra-spacing-6);}@media screen and (min-width: 48rem){.css-3pkvku{padding:var(--chakra-spacing-8);}}

Overall Improvement

Across all tiers, when weighted by production frequency, the customer's average accuracy moved from ~75% to ~92%.

The largest gains came from stabilizing the easy and medium cases—where the agent actually knew the answer but simply couldn't produce it consistently before training.

##### 1. Non-Regression Tests

.css-hypceg{display:grid;grid-template-columns:repeat(1, minmax(0, 1fr));gap:var(--chakra-spacing-4);margin-bottom:var(--chakra-spacing-3);}@media screen and (min-width: 30rem){.css-hypceg{grid-template-columns:repeat(2, minmax(0, 1fr));}}

Before

~95%

After

~100%

These were the "must not break" scenarios.

##### 2. Easy Test Cases ("Tau" Passes)

Before

~90%

After

~97%

50 cases × repeated Tau evaluations.

##### 3. Medium Test Cases

Before

~82%

After

~95%

Another 50 cases, each with 15 total runs (5 Tau passes × 3 multiplicity).

##### 4. Hard Test Cases

Before

~50%

After

~77%

These were structurally complex or required tools the customer didn't actually have.

##### Overall Improvement

Across all tiers, when weighted by production frequency, the customer's average accuracy moved from ~75% to ~92%.

.css-12kxcgs{font-size:var(--chakra-font-sizes-sm);color:var(--chakra-colors-gray-300);line-height:1.8;font-style:italic;}@media screen and (min-width: 48rem){.css-12kxcgs{font-size:var(--chakra-font-sizes-md);}}

The largest gains came from stabilizing the easy and medium cases—where the agent actually knew the answer but simply couldn't produce it consistently before training.

### Conclusion

Across the entire system, the biggest driver of improvement was still the same core idea: if you fix the prompts and clean up the context, everything downstream becomes more reliable. Most of the original failures weren't due to lack of capability—they were due to noise, ambiguity, and inconsistent framing. Once those were removed, the agents finally behaved the way the customer always expected them to.

But the most exciting part wasn't just rewriting prompts. It was discovering that we could expose entirely new trainable parameters—tool grouping, layered planning, adaptive context flags, and even reusable "skills"—that allowed the algorithm to automate the parts of agent design that normally require deep manual effort. Instead of treating prompt engineering and context shaping as static, human-driven tasks, we turned them into parameters the system could optimize on its own.

The end result was a move from 75% → 92% accuracy on real customer queries, driven not just by better text, but by a more structured, more learnable agent architecture. Prompt and context optimization will always matter most, but these new trainable components show how far you can push automation when you treat agents as systems that can be continuously trained—not manually tweaked.

##### Note on Anonymization and Confidentiality

##### Note on Technical Simplification
