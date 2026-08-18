# Scale AI — VC Analyst Investment Memo

**YC Batch:** S16 | **Location:** San Francisco, CA | **Category:** AI Infrastructure / Data Labeling / Government AI
**Team:** 500 | **Founded:** 2016 | **Website:** http://scale.com
**Data Confidence:** High — Extensive public reporting; multiple confirmed news items including $1B raise at $13.8B valuation (May 2024) and Meta's ~$15B stake acquisition with CEO departure (June 2025); revenue figures corroborated across Bloomberg, Fortune, and The Information.

---

## Industry Reality and Underlying Pain

Every frontier AI model starts with data. The quality, diversity, and human-evaluated accuracy of training data determines the capability ceiling of the model trained on it. This is not an academic claim — it is the empirical lesson from a decade of model development: models trained on carefully curated, human-verified data outperform models trained on web-scraped raw data on virtually every benchmark that matters.

The AI training data problem has two distinct phases. The first is data labeling: taking raw data (images, audio, text, sensor feeds, video) and adding the ground-truth annotations that supervised learning requires. The second — and increasingly more important — is RLHF (reinforcement learning from human feedback): using human preference judgments to align model outputs to desired behaviors, safety standards, and accuracy requirements. RLHF is what turned GPT-3 (capable but unreliable) into ChatGPT (reliable enough for mass deployment).

Scale AI was founded in 2016 as an API for human-in-the-loop data labeling — primarily for autonomous vehicles, which needed enormous volumes of labeled sensor data (LiDAR point clouds, camera image annotations, radar tracks) to train perception models. The problem at that time was throughput: annotation tasks were being done by individual freelancers on platforms like Mechanical Turk with no quality control infrastructure. Scale built the quality infrastructure — consensus mechanisms, annotator calibration, adversarial quality checks — that turned raw crowd labor into production-quality training data.

What Scale recognized earlier than most was that AI development is permanently bottlenecked on data quality, not just data volume. A company with 1,000 labeled examples at 99.9% accuracy will outperform a company with 100,000 examples at 90% accuracy on most real-world tasks. This insight — that the most valuable intervention in the AI stack is data quality infrastructure, not compute or model architecture — has proven correct and has grown in relevance as AI deployment has moved from research to production.

## Why This Problem Deserves a Company Now

Scale AI's original thesis has been validated by the explosive growth of the AI industry itself. The company exists because the problem is real and large, and it has captured the dominant market position in its segment. The more interesting analytical question for a current investment memo is whether the business model is durable given three forces that have emerged since Scale's founding: the shift to RLHF-dominant training, the entry of AI labs as both customers and would-be competitors, and the dramatic corporate restructuring following the Meta deal.

The scale of opportunity has clearly materialized. Scale's revenue reached approximately $1B in 2024 and was tracking toward $2B in 2025 — a growth rate that confirms both the market size and Scale's share of it. The customer list (Meta, Microsoft, OpenAI, DoD, US Army, GM, Toyota Research Institute) is the blue-chip tier of AI development, which validates the product-market fit and the quality of the infrastructure Scale has built.

The timing argument today centers on the permanence of the data quality bottleneck even in an era of synthetic data and self-supervised learning. The empirical finding is that synthetic data generation quality asymptotes quickly: models trained primarily on synthetic data degrade in reasoning, factual accuracy, and alignment quality in ways that are hard to recover without reintroduction of human-verified signal. RLHF from human experts — particularly at the frontier of capability (graduate-level science, legal reasoning, code generation) — remains irreplaceable.

## What Customers Did Before

Before Scale, AI development organizations handled training data in two ways. Academic research groups used publicly available datasets (ImageNet, COCO, SQuAD) that had been painstakingly created by researchers and crowdsourced volunteers — datasets that existed because someone had been willing to do enormous annotation work for non-commercial purposes. These datasets were inadequate for production deployment because they were too small, too domain-specific, and not continuously updated.

Commercial organizations (early autonomous vehicle companies like Waymo, Cruise, and Uber Advanced Technologies) built internal annotation teams — dozens to hundreds of employees doing full-time data labeling — or managed outsourced annotation through direct relationships with offshore annotation vendors in the Philippines, India, and Eastern Europe. This approach was expensive to staff, slow to scale, inconsistent in quality, and entirely opaque in terms of annotator error rates and bias patterns.

The Mechanical Turk and Figure Eight approach offered faster scale but worse quality: tasks completed by anonymous crowdsourced workers with no domain expertise and no accountability for error rates. For consumer applications with fuzzy quality requirements, this was adequate. For safety-critical systems (autonomous vehicles, medical AI) where a 1% label error rate could have catastrophic consequences, it was not.

## Product Mechanics

Scale's current product suite has expanded well beyond its original annotation API into four broad categories.

Data Engine covers the original annotation business: a platform that accepts data ingestion from customers, routes annotation tasks to a managed labeler network with appropriate domain expertise, applies quality control mechanisms (consensus, review, calibration), and returns verified labeled data via API. Coverage spans text, images, video, audio, 3D point clouds (LiDAR), and documents.

RLHF and Model Alignment services produce the human preference data and expert feedback that enable frontier model training. This is now the highest-value and fastest-growing segment. Producing quality RLHF data requires expert-level human evaluators (PhD scientists, lawyers, doctors, domain specialists) rather than general-purpose annotation workers — a fundamentally different workforce management challenge that creates significant barriers to entry.

Evaluation and Benchmarking (Scale Leaderboard, Evaluation API) provides third-party capability assessment for AI models. As AI labs need independent credibility for their models' safety and capability claims, Scale's position as a neutral infrastructure layer creates an evaluation business architecturally independent from training.

Government and Defense (Scale Federal) provides AI data services, evaluation, and analysis tools to US federal agencies — including the Department of Defense's Defense Innovation Unit, CDAO, and the US Army. This segment offers defense-grade pricing (high-ACV, multi-year contracts), recurring revenue through program extensions, and strategic relationships that create a durable moat in a segment most AI companies cannot access.

## Key Wedge and Differentiation

Scale's primary moat is operational: the company has built the workforce management infrastructure, quality control systems, and domain expert networks to produce high-quality training data at volumes and in task types that no competitor has been able to replicate at the same scale. The "90% of the world's leading generative AI model builders are powered by Scale" claim reflects a network effect in quality reputation: the best AI labs use Scale, which attracts the best annotators, which produces better data, which attracts more labs.

The government business represents a secondary moat that most AI companies cannot replicate. Scale Federal has navigated the security clearances, compliance requirements, and contracting vehicles required to work with classified programs. This infrastructure took years to build and represents a genuine barrier to entry. Multi-year government contracts have predictable cash flows and are less subject to the budget volatility of commercial AI labs.

The evaluation and benchmarking business is a strategic asset because it positions Scale as a neutral infrastructure layer rather than a competitor to the labs it serves. If Scale is the independent evaluator of frontier models, it is in a structurally different relationship with those labs than a competitor data company would be.

## Customer Profile

Scale serves three distinct customer profiles. AI labs and model builders (OpenAI, Meta, Microsoft, Google DeepMind, Anthropic) represent the highest-revenue segment and the most direct relationship to the core product. These customers need continuous streams of high-quality training data and RLHF feedback as they run training runs. Revenue is correlated with training run timing — lumpy but structurally recurring.

Enterprise AI adopters (GM, Toyota, Instacart, Brex, Flexport) use Scale for domain-specific data creation: automotive sensor labeling, e-commerce product data annotation, financial document processing. These customers typically have smaller volumes than AI labs but more predictable purchase patterns.

Government and defense customers (DoD, CDAO, US Army) represent a strategically distinct segment with the longest contract durations, highest compliance requirements, and most predictable revenue profiles.

## Business Model and Pricing

Scale's revenue model is primarily consumption-based (volume of data labeled, volume of RLHF feedback tasks completed, API call volume) with multi-year contract commitments at the largest customers. The government business operates on fixed-fee government contracts with defined deliverables and timelines.

Revenue metrics: approximately $1B in 2024 revenue, tracking toward $2B in 2025, with the company stating expectations of near-term profitability. The $13.8B valuation at the May 2024 $1B fundraise (with Amazon, AMD as new investors alongside existing investors) implies a 13-14x revenue multiple — high but consistent with infrastructure businesses with strong growth rates and government contract diversification.

The Meta deal (June 2025) — Meta paying approximately $15B for a Scale AI stake while Alexandr Wang joined Meta — represents an extraordinary outcome for S16 investors but introduces material uncertainty about Scale's independence and strategic direction.

## Competitive Landscape

In data annotation, Appen (public, declining revenue), Surge AI (higher-quality niche), and Labelbox (annotation tooling platform rather than managed service) occupy adjacent positions. None have Scale's volume capabilities or quality reputation.

In RLHF specifically, the largest AI labs have begun building internal RLHF teams. However, the volume requirements for frontier model training exceed what any lab can staff internally, sustaining Scale's commercial position.

In the government segment, Palantir (data analytics and AI for defense), Booz Allen Hamilton (government AI services), and Leidos represent the incumbent contractor infrastructure that Scale competes with for AI data programs. Scale's technical credibility with frontier AI labs is a differentiated position in government sales.

## Expansion Path

Scale's expansion path is bifurcated between its commercial AI lab business and its government business. On the commercial side, the natural expansion is further up the AI value stack: from data and evaluation into model fine-tuning services or AI application layer services. However, this direction puts Scale in competition with its largest customers (OpenAI, Anthropic), which is a structural tension.

The government direction is cleaner: expanding Scale Federal from current programs into allied governments (UK, Australia, other Five Eyes members), expanding the range of defense AI programs covered, and deepening the classified programs business. This segment can grow significantly without creating channel conflict with commercial customers.

The evaluation business has expansion potential as AI regulation matures: government regulators in the EU (AI Act), US (pending federal AI legislation), and sector-specific regulators will increasingly require independent AI capability and safety assessments. Scale's position as the independent evaluator of frontier models positions it well to be a regulatory infrastructure layer — analogous to rating agencies in financial markets.

## What Is Missing from Public Data

The Meta deal introduces the most significant uncertainty. Alexandr Wang's departure to lead Meta AI changes the leadership dynamic; the implications for Scale's strategic independence and its relationship with OpenAI and Anthropic (who are now more directly in competition with Meta) are not fully public. Revenue concentration risk — the fraction of Scale's $2B revenue that comes from Meta, OpenAI, and Microsoft specifically — is not disclosed, and concentration in three to five customers creates meaningful revenue volatility risk. The government business revenue as a fraction of total revenue is not disclosed, though it is strategically significant.

## Founder Interview Questions

1. Alexandr Wang has joined Meta — who is running Scale day-to-day, and how has the departure of the founder/CEO affected the relationship with customers like OpenAI and Anthropic, who are now more directly competitive with Meta?

2. Meta is both your largest customer and your new strategic investor — how do you structurally ensure that OpenAI, Anthropic, and Google DeepMind remain comfortable sharing their training data requirements and model evaluation with a company where Meta holds a significant stake?

3. The AI labs you serve have been building internal RLHF teams and experimenting with synthetic data — what fraction of the training data work that Scale did in 2022 has been internalized by your top customers, and how has Scale's role evolved in response?

4. Scale Federal is described as a significant business — what percentage of total revenue does the government segment represent, and how does the blended gross margin on government contracts compare to commercial annotation and RLHF work?

5. Your revenue grew from approximately $1B (2024) toward $2B (2025) — how much of that growth came from expanding wallet share at existing customers versus net new customer acquisition, and what does the top-10 customer revenue concentration look like?

6. The evaluation and benchmarking business (Scale Leaderboard) is structurally valuable as a neutral third party — are you seeing enterprises and regulators pay for evaluation services, or is it primarily an AI lab credibility asset rather than a standalone revenue stream?

7. Synthetic data generation has been advancing rapidly — at what point, if ever, does high-quality synthetic data reduce the need for human-in-the-loop annotation at the volumes Scale currently provides?

8. The $15B Meta deal implies an extraordinary return for early investors — does Scale operate as a fully independent company in its day-to-day decision making, or does Meta's stake create any governance, strategy, or customer conflict constraints?

9. What are the top three enterprise verticals outside AI labs and government that you are targeting for growth, and what does the typical land-and-expand motion look like in those verticals?

10. Given the valuation trajectory ($13.8B in May 2024), the Meta deal terms, and the leadership transition, what does Scale's go-forward capitalization table and strategic autonomy look like — is Scale on a path to IPO, acquisition, or continued private growth?
