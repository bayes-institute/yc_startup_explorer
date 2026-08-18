# Velvet — Investment Memo

**Batch:** YC F25 | **Stage:** Early | **Team:** 4 | **Location:** San Francisco | **Founded:** 2025

---

## 1. Industry Reality and Underlying Pain

Multimodal AI is the frontier on which every major AI lab is competing. Yet producing the training data and evaluation benchmarks that actually move model capabilities forward remains deeply manual, fragmented, and expertise-scarce. The bottleneck is not compute or architecture talent; it is high-quality labeled data paired with rigorous evals that measure whether a model understands the world spatially and temporally, not just linguistically.

As of mid-2026, nearly all commercially deployed models exhibit two conspicuous weaknesses: poor spatial reasoning and latency that feels uncanny in interactive settings. These are direct consequences of training pipelines that underinvest in multimodal data curation and evaluation. Labs building frontier models must purchase or commission specialized datasets and evals to close these gaps, but the market of credible suppliers is thin. General-purpose data labeling shops such as Scale AI, Surge, and Appen can deliver volume but rarely the domain expertise in video understanding, spatial reasoning, or interactive modality tasks that frontier labs require.

---

## 2. Why This Problem Deserves a Company Now

Three forces converge to make this the right moment. First, every major AI lab — OpenAI, Google DeepMind, Anthropic, Meta FAIR, xAI, Mistral — is racing to ship multimodal products. The competitive window is short and the cost of falling behind on spatial reasoning is enormous. Demand for specialized multimodal training data and rigorous evals is at an all-time high and accelerating.

Second, the evaluation problem is becoming critical infrastructure. As models proliferate and benchmark gaming becomes widespread, labs and enterprises alike need evals they trust — designed by researchers who understand the capability landscape, not by annotation vendors who optimize for throughput. Velvet's positioning as a data lab rather than a labeling shop signals an aspiration to own the intellectual layer of this market.

Third, the supply side has not kept pace. Most existing data vendors were built for NLP and computer vision classification tasks from a prior era. Building robust multimodal datasets — particularly video-based spatial reasoning tasks — requires expertise at the intersection of ML research and content production, a combination that Velvet's founding team uniquely embodies.

---

## 3. What Customers Did Before

Before specialized vendors like Velvet, AI labs cobbled together data through a patchwork: scraping publicly available video and image datasets, commissioning general-purpose labeling firms with limited domain knowledge, relying on internal research teams to create small evaluation sets that were expensive and slow to scale, and paying academic research groups through grants and consulting arrangements. Enterprises trying to fine-tune multimodal models often had no good option and used whatever was closest — resulting in models that performed poorly on the specific modalities that mattered most.

---

## 4. Product Mechanics

Velvet describes itself as a multimodal data lab, implying a combination of research-grade expertise and production data pipeline capability. The core offering appears to be custom dataset creation for multimodal model training with particular depth in video data and spatial reasoning tasks; evaluation set construction and benchmark design to measure interactive and spatially-aware model capabilities; and close collaboration with AI labs and enterprises to understand specific capability gaps and translate them into data collection workflows.

The lab framing is deliberate — it signals that Velvet is not a commodity labeling shop but a research-first partner that understands what data actually moves model capabilities. This positioning aligns with founder Lucas Mantovani's background as the youngest member of Meta FAIR's video data team, where he would have seen firsthand how data decisions translate into model behavior at frontier scale.

The product is early-stage and appears to be offered in close partnership with a small number of anchor clients. The nature of the work — specialized enough to require deep ML expertise, large enough to require production infrastructure — suggests a services-led initial model transitioning toward a more productized platform over time.

---

## 5. Key Wedge and Differentiation

Velvet's core differentiation is founder pedigree fused with a specific, underserved research thesis. Lucas Mantovani's background at Meta FAIR on video data gives the company a credibility signal that generic data vendors cannot replicate — he has shipped multimodal training data at frontier scale. This is meaningful in a market where buyers are themselves research-sophisticated and can quickly detect whether a vendor understands the actual capability landscape.

The spatial reasoning and interactive latency thesis is a specific bet: Velvet believes this is the next major frontier of multimodal capability, and they are building data assets and evals around that thesis before the broader market catches up. If correct, this positions them as the category-defining vendor in a wave of demand rather than a latecomer building to a crowded spec.

The key open question is whether this remains a research-consulting boutique or becomes a defensible data platform. The wedge works best if Velvet can convert early lab relationships into exclusive or preferred supplier positions before more capitalized competitors enter the niche.

---

## 6. Customer Profile

Primary buyers are ML research and training teams at frontier AI labs — Meta FAIR, Anthropic, OpenAI, Google DeepMind, xAI, Mistral — building or fine-tuning multimodal foundation models; enterprise AI teams within large technology companies such as Apple, Microsoft, Adobe, and Amazon deploying proprietary multimodal applications; and emerging multimodal startups that need training data and evals but cannot build internal data pipelines at early stage.

The buyer persona is a research scientist or ML engineering lead with budget authority over training infrastructure. These buyers care intensely about data quality, domain specificity, and the research credibility of their vendor. They are not purchasing on price — they are purchasing on trust that the data will actually move their model benchmark numbers.

---

## 7. Business Model and Pricing

Public information is limited, but the likely model is project-based contracts for dataset creation and eval design, priced on scope, complexity, and volume. Given the research-intensive nature of the work, initial deals are likely in the six-figure to seven-figure range for substantive data programs, with potential for recurring eval refresh engagements as models iterate.

The strategic aspiration is almost certainly to move toward a more scalable platform model — where proprietary datasets, eval frameworks, and possibly a data marketplace enable unit economics that do not scale linearly with headcount. Achieving this requires converting early bespoke engagements into reusable data assets and standardized evaluation tooling.

---

## 8. Competitive Landscape

Scale AI is the dominant player in AI data, well-capitalized and expanding into frontier lab relationships. It competes on volume and enterprise sales motion but is less differentiated on specialized research-grade multimodal tasks. Surge HQ offers human-in-the-loop annotation with a focus on quality, strong in NLP and general vision but less specialized in spatial and video reasoning. Appen is a legacy data vendor declining in market relevance as AI-native competitors emerge. Coactive AI and Twelve Labs focus on video understanding and search infrastructure — adjacent but not direct competitors in data labeling.

The biggest competitive threat is internal lab teams: frontier labs at Meta and Google have massive internal data engineering organizations and may choose to build rather than buy certain specialized data types. Academic collaborations also represent a low-cost alternative for early-stage capability exploration.

Velvet's competitive advantage is the combination of frontier ML expertise and agility — they can move faster and iterate more closely with customers than a large vendor, while credentialing above what academic groups can deliver on production timelines.

---

## 9. Expansion Path

Near-term: Deepen relationships with two to three anchor AI labs, building proprietary datasets and eval frameworks that become de facto standards for measuring spatial reasoning progress.

Medium-term: Develop a reusable data platform — a curated library of multimodal training data, eval benchmarks, and annotation tooling — that can be licensed to a broader market beyond bespoke projects, improving margins dramatically.

Long-term: As multimodal AI expands into robotics, augmented reality, autonomous vehicles, and embodied agents, the demand for world-model training data (spatial, temporal, physics-grounded) becomes enormous. Velvet is positioned to be the data infrastructure layer for the embodied AI wave if they execute well on the current multimodal bet. International expansion and sector-specific dataset collections — medical imaging, industrial video, retail shelf intelligence — represent natural product extensions once the core capability is established.

---

## 10. What Is Missing from Public Data

Revenue figures or contract sizes are completely absent — it is unclear whether Velvet has closed paying customers yet or is still in the research-partnership or design-partner stage. The team of 4 raises questions about production capacity, since specialized data work at frontier lab scale typically requires larger annotation and QA teams; the business model for scaling labor without diluting quality is not described. There is no clarity on what multimodal data lab means structurally — whether this is primarily a human-annotation-powered business, a proprietary ML pipeline, or a combination, which determines capital efficiency entirely.

The thesis around spatial reasoning and latency is stated but the specific data modalities, task formats, and evaluation methodologies are not described publicly. Customer pipeline and any signed contracts are unknown. How the company differentiates from Scale AI's high-quality research tier — Scale Data Engine, which already serves OpenAI and Meta — is not articulated. Equity split between the two founders and any key research hires are not disclosed.

---

## 11. Founder Interview Questions

1. You describe Velvet as a multimodal data lab focused on spatial reasoning — what specific data types and task formats have you shipped to customers so far, and what does a typical engagement look like end-to-end?

2. Lucas Mantovani, you were at Meta FAIR on the video data team — what did you observe about how frontier labs think about buying versus building specialized multimodal data, and where did you see the biggest unmet need?

3. With a team of four, how do you scale production capacity for large data programs without either compromising quality or becoming a low-margin human-in-the-loop shop?

4. Scale AI has invested heavily in serving frontier labs and has deep relationships at OpenAI, Meta, and others — how do you win deals against them, and what have you learned about where labs prefer a specialized vendor over Scale?

5. The eval side of your offering is potentially more defensible than the data side — do you think of yourself primarily as a data company, an evaluation company, or a research company, and how does that shape what you build next?

6. You mention that nearly all models lack spatial reasoning as of mid-2026 — what is your specific thesis about why this gap persists, and what data characteristics are necessary to close it?

7. What does your current revenue look like, and what are the unit economics of a typical project — how much of the cost is human labor versus ML tooling?

8. Who are your anchor customers today, and what does the path to a second and third similar relationship look like — is this a referral-driven market or do you need a dedicated sales motion?

9. You are building in a space where the customer may eventually invest in internal data teams rather than buy externally — how do you think about the risk of disintermediation, and what makes the external vendor relationship sticky over time?

10. What is the long-term vision — are you building toward a proprietary data platform and benchmark library that generates recurring revenue, or is the exit path more likely a strategic acquisition by a lab or large data infrastructure company?
