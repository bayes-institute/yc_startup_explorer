# Why Loss Runs Are the Hardest Document in Insurance Automation | Adaptional

**URL:** https://www.adaptional.com/blog/why-loss-runs-are-the-hardest-document-in-insurance-automation
**Description:** Loss runs are simple. They are structured, consistent tables listing every historical loss for an account—the sort of document a large-context model should be able to parse and extract from without issue.

---

## Why Loss Runs Are the Hardest Document in Insurance Automation

## Why Loss Runs Are the Hardest Document in Insurance Automation

#### Why Loss Runs Break Even the Best Extraction Systems

Loss runs are simple.

They are structured, consistent tables listing every historical loss for an account—the sort of document a large-context model should be able to parse and extract from without issue.

In practice, though, this is far from the truth.

Figure 1. Loss Run Example

Loss runs are precisely where extraction systems break. The documents are long, inconsistent, and unforgiving.

#### Context Window Pressure

Figure 3: How Long Documents Break LLM Reasoning

Even when an entire PDF fits inside a model’s context window, accuracy drops as the document grows. Long reports cause models to:

Treat summaries as standalone losses
Lose track of where a claim first appeared
Produce inconsistent values for the same fields
Miss subtle differences between rows

You cannot simply dump a 100-page PDF into a model. That is not a solution. It’s a stress test.

You need structure before you need scale.

The context window problem naturally leads to the second major issue: criticality.

#### The Real Bottleneck: Criticality

Loss runs have no tolerance for error.

If a property schedule is slightly off, someone can fix it. If a driver list misses a low-severity detail, the impact is contained.

Loss runs do not offer that luxury.

Missing a large loss is a pricing error. In some cases, it becomes a regulatory problem. The system must therefore be designed around not missing. It doesn’t matter how elegant the model is if it drops a seven-figure claim buried halfway through the file.

This matters even more because explainability and reliability are already pressure points for AI adoption. Loss runs hit both. They contain financial history, determine risk appetite, and shape premium decisions. When stakes are high, tolerance for mistakes collapses.

Figure 4: High-Stakes Errors in Loss Run Extraction

#### A System That Mirrors How Underwriters Actually Read

The extraction pipeline becomes far more reliable when it follows the habits of an underwriter.

Start with structure. Separate tables from summaries. Merge rows split across pages. Remove repeated totals. Once the layout is normalized, extraction becomes predictable.

Then assign stable identities to each claim. Use claim numbers when available. When they’re missing or unreliable, anchor on combinations of fields such as date, description, and location. The goal is simple: every appearance of the same loss collapses into one record.

Next, apply a secondary model-based validation pass. Feed the extracted output back into an LLM and ask it to proofread for internal consistency—mismatched totals, duplicated claims, missing fields, or values that contradict the source document. This mirrors a junior reviewer scanning for obvious issues before escalation.

Finally, validate high-severity losses independently. Scan for anything above a dollar threshold. Reconcile claim-level totals with carrier-level totals. If something looks off, surface it immediately for human review.

As criticality increases, accountability becomes non-negotiable. When choosing between an LLM and a human, responsibility must remain with the human.

#### Closing Thought

The ethos behind automation is efficiency.

But efficiency, like any metric, has tradeoffs. Not every task should be pushed toward full end-to-end automation simply because the tools allow it. The goal is meaningful impact and not automation for its own sake.

It’s easy to claim that higher precision solves the problem. It doesn’t. Criticality isn’t a model issue; it’s an inherent property of the document. Loss runs matter because the information inside them matters. High-value documents create high-stakes extraction.

While we’ve outlined ways to improve consistency, reconciliation, and context handling, everything rests on one premise:

The system cannot miss.

#### Acknowledgements

### Related Articles

##### Foundation Models Hit 94% on Insurance Docs. So What’s Left?

##### When Rules Don't Work: Why Insurance Automation Needs Reasoning, Not Templates

### See what your sampling misses.
