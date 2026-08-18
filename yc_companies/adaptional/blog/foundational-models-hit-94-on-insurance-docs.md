# Foundation Models Hit 94% on Insurance Docs. So What’s Left? | Adaptional

**URL:** https://www.adaptional.com/blog/foundational-models-hit-94-on-insurance-docs

---

## Foundation Models Hit 94% on Insurance Docs. So What’s Left?

## Foundation Models Hit 94% on Insurance Docs. So What’s Left?

#### Introducing LossBench

To understand how well AI systems handle insurance document processing, we introduce LossBench, a benchmark designed to evaluate foundation models on realistic insurance documents. We focus on loss runs because they are both widely used across insurance workflows and among the most challenging documents to process automatically.

Loss runs contain many of the structural complexities underwriters encounter in practice: multi-page PDFs, stitched layouts, wrapped rows, repeated summaries, and inconsistent formatting. LossBench includes over 1,000 real-world extraction tasks, with documents ranging from fewer than 10 claims to more than 400 individual rows.

With LossBench, we can measure off-the-shelf performance from publicly available models. In practice, accuracy on arbitrarily long loss runs can exceed 95% when system-level scaffolding techniques such as chunking, deduplication, and, more recently, recursive language models are applied.

‍To be clear, LossBench is designed to measure baseline model capability, not the maximum achievable performance with external scaffolding.

The top-line results were unexpected. AD8 (Adaptional's model) achieved an average F1 score of 94.9%, while Gemini Flash achieved 94.6%, a difference of just 0.3%. Claude Opus 4.5 and GPT-5.2 followed at 88.8% and 88.7%, respectively.

#### Diving Deeper into the Numbers

Insurance documents do not become difficult gradually. They become difficult suddenly once they exceed a certain level of structural complexity.

We observed this inflection point consistently in documents exceeding roughly 100 rows. Below this threshold, most models maintain accuracy above 90%. Beyond it, performance begins to diverge significantly:

When segmented by document size, Claude Opus 4.5 drops from over 99% on small documents to 36.4% on large ones. GPT-5.2 falls to 51.6%. Gemini Flash performs significantly better at 84.9%, but still shows measurable degradation. AD8 maintains 88.8%, with a much smaller decline relative to its baseline.

At first glance, this looks like a simple context window problem. As inputs grow larger, models struggle to maintain consistent reasoning across the entire document — a phenomenon often described as context rot.

But the aggregate number hides something more specific. When we break performance down by failure mode, a clearer pattern emerges.

#### What if we use OCRs instead of passing raw PDFs?

Structured preprocessing directly addresses this failure mode. We compare performance between passing OCR-extracted text and passing raw PDFs, and find that F1 improves consistently, with gains that scale with document complexity:

GPT-5.2's smaller gain in the 70+ bucket likely reflects stronger native PDF performance in that range, not a degradation from preprocessing on the largest documents.

#### The Reliability Gap

Structured preprocessing improves performance, but it does not resolve the underlying inconsistency. This gap in performance becomes more important when considering the criticality of the documents themselves. Loss runs are not tolerant of omission. Missing a single large claim can materially affect underwriting decisions, pricing, and regulatory compliance. As a result, reliability is not measured only by average accuracy, but by consistency across all documents.

We evaluated consistency using standard deviation across test sets. AD8 showed a standard deviation of 6.2%, while GPT-5 Mini showed 28.2%, including worst-case failures as low as 7.3% accuracy. Even frontier multimodal systems exhibited brittleness. Gemini Flash achieved near-perfect results on some loss runs but complete extraction failure on others depending on input format.

#### Closing Thoughts

Foundation models have rapidly commoditized baseline extraction. Tasks that once required specialized systems can now be handled reasonably well by general models.

At a purely numerical level, this convergence is logical. Vertical products improve alongside foundation models, but the metrics themselves have a fixed ceiling. There is only 100% precision, 100% recall, and 100% accuracy to achieve. The gap cannot widen indefinitely. Mathematically, the gap must close.

But products are not evaluated in a vacuum. They are evaluated in business contexts. Many workflows require more than raw extraction. They require guarantees such as completeness, consistency, and explainability.

These guarantees do not come from the model alone. They must be enforced at the system level. This shifts where value accumulates.

As models improve, access to intelligence becomes less differentiating. What remains scarce is applying that intelligence exhaustively and reliably across messy, real-world inputs.

#### Data

We’ve shown the results from our tests here, but you can also run these experiments yourself or use the dataset for your own research with LossBench.

#### Acknowledgements

Article written by Jeffrey Xie

### Related Articles

##### When Rules Don't Work: Why Insurance Automation Needs Reasoning, Not Templates

##### Why Loss Runs Are the Hardest Document in Insurance Automation

### See what your sampling misses.
