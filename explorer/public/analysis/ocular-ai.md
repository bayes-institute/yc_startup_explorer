# Ocular AI â VC Investment Memo

**Batch:** W24 | **Stage:** Early (8-person team) | **Category:** AI Infrastructure, Training Data, Speech/Multimodal Datasets

---

## 1. Industry Reality and Underlying Pain

The frontier AI model training cycle has a well-understood structure: data collection, data cleaning, model training, evaluation, and iteration. For most of the last decade, the data collection phase was treated as a solved problem — scrape the internet, license Common Crawl, ingest Wikipedia and GitHub, and you had enough to train capable models.

That assumption has broken down. Models trained on internet-scale data can now pass bar exams and solve olympiad-level mathematics. What they cannot reliably do is negotiate with the nuance of an experienced deal-maker, diagnose with the pattern-recognition of a seasoned radiologist, speak with the warmth and prosodic timing of a native multilingual speaker, or comfort a patient in distress with culturally appropriate emotional calibration. The internet contains descriptions of these behaviors but not the high-fidelity, structured demonstrations of them that models need for deep capability acquisition.

The specific pain for AI labs and enterprises is that scaling compute and data volume has produced diminishing returns on human-nuance tasks. A model trained on 10x more internet text does not become meaningfully better at detecting the inflection of distrust in a negotiation pause. These capabilities require purpose-built, expert-labeled, expertly-performed datasets that the open internet cannot provide. The bottleneck has shifted from compute to data quality and specificity.

---

## 2. Why This Problem Deserves a Company Now

The AI training data market has existed for years (Scale AI, Appen, Surge AI have all been in this space), but 2023-2025 marks the moment when the specific capability gap Ocular is addressing becomes commercially urgent.

**The multimodal moment:** As frontier labs extend beyond text into voice, vision, and real-time conversation, the data requirements become qualitatively different. Full-duplex conversational audio — where two speakers overlap, backchannels happen, and disfluencies are natural — does not exist at scale in labeled form. The Fisher Corpus has been the academic standard for decades; it is inadequate for training voice AI that needs to handle real human conversation across accents and languages.

**The voice AI product wave:** Every major AI lab is building or has built a real-time conversational AI product (OpenAI Voice Mode, Google Gemini Live, ElevenLabs, Hume AI, etc.). All of them need training data that captures what authentic human conversation sounds like. The demand for high-quality conversational datasets has gone from academic to urgently commercial.

**Expert knowledge encoding:** As AI moves into medicine, law, finance, and specialized engineering, the limiting factor is access to expert-performed demonstrations of complex reasoning tasks. You cannot scrape an expert radiologistâs thought process from the internet. You need a network of elite professionals willing to record, annotate, and explain their reasoning. Building that network is non-trivial; it is a proprietary asset.

---

## 3. What Customers Did Before

Frontier AI labs and enterprise ML teams have historically sourced training data through multiple inadequate channels:

- **Synthetic data generation:** Using existing models to generate training examples. Useful for some tasks but creates capability ceilings — the synthetic data cannot teach capabilities the generating model does not already have.
- **Existing academic corpora:** Fisher (telephone conversations), LibriSpeech (audiobook readings), Common Voice (crowdsourced voice). These are clean but not representative of nuanced, multi-accent, multi-language, full-duplex conversational audio needed for modern voice AI.
- **Large-scale crowdsourcing platforms:** Mechanical Turk, Appen, Prolific. Good for annotation tasks and simple data collection but do not provide access to elite domain experts and produce data that reflects crowd-level rather than expert-level performance.
- **Internal data collection:** Some large companies run internal data collection programs, but building the infrastructure, the annotator network, and the quality control pipeline is expensive and distracts from model development.
- **Web scraping of audio content:** Podcasts, YouTube, broadcast transcripts — useful for building recognizable vocabulary but not suitable for teaching conversational dynamics or domain-specific expertise.

None of these approaches solves the problem Ocular is targeting: structured, expert-performed, cross-cultural, full-duplex conversational data with rich annotation at scale.

---

## 4. Product Mechanics

Ocular AI operates as an applied research lab and data foundry with two primary outputs:

**Published datasets (open and commercial):**
- *Multi-Accent English ASR Dataset:* 10+ hours of audio across 11 countries, balanced by gender and accent, designed for automatic speech recognition model training. Open-sourced as a lead generation and credibility mechanism.
- *Full-Duplex Conversational Datasets:* Multi-speaker conversations in American English, French, Arabic, Spanish, Indonesian, Russian, Mandarin, Vietnamese, Japanese, Thai, German, Hindi, Korean, and Polish — with overlapping speech, backchannels, and natural disfluencies preserved in stereo.
- *Domain-Specific Speech Datasets:* Custom corpora for specific professional or industry contexts.
- *Annotation and Evaluation Datasets:* Labeled datasets used for model benchmarking and RLHF-adjacent evaluation tasks.

**Expert Network and Data Foundry:**
The deeper moat is the operational infrastructure: a curated network of domain experts (surgeons, negotiators, therapists, engineers, native multilingual speakers) who are engaged to perform, annotate, and explain their expertise in a structured format. This is less a data pipeline and more a professional services-meets-research-lab model — harder to replicate than software, but also harder to scale.

**Custom data partnerships:**
For large labs and Fortune 100 enterprises, Ocular likely creates bespoke datasets aligned to specific capability targets — for example, a financial services firm wanting an AI that can negotiate loan modifications across multiple language communities, or a healthcare company needing a voice AI that sounds empathetic in patient discharge conversations.

---

## 5. Key Wedge and Differentiation

Three genuine differentiators set Ocular apart from generic data vendors:

**1. Specificity of the gap they fill.** Ocular is not competing for basic annotation work (image labeling, text sentiment tagging) where Appen and Scale have entrenched cost advantages. They are going after the specific, underserved need for high-fidelity, full-duplex, multilingual, expert-performed data — a category where the incumbents have not invested.

**2. Research credibility.** The manifesto and published open-source dataset establish Ocular as a serious technical actor, not a data broker. Frontier AI labs want to work with organizations that understand why the data matters, not just organizations that can execute a collection contract. The foundersâ backgrounds — Michael Moyo (Computer and Biomedical Engineering) and Louis Murerwa (CS at Dartmouth, Google NYC distributed systems) — give them the technical credibility to have peer conversations with ML research teams.

**3. The Expert Network asset.** Building relationships with elite professionals who trust the company enough to share and annotate their expertise is a non-trivial organizational accomplishment. Once established, this network compounds: experts refer other experts, domains expand through trust, and the volume of proprietary data grows in ways that cash cannot simply replicate.

---

## 6. Customer Profile

**Primary customer type A — Frontier AI Labs:** OpenAI, Anthropic, Google DeepMind, Meta FAIR, Mistral, Cohere, and the wave of voice-AI-specific companies (ElevenLabs, Hume, Sesame AI). These labs have large data budgets and are increasingly constrained by data quality rather than compute. A single contract with a major lab could be meaningful revenue for an 8-person company.

**Primary customer type B — Fortune 100 Enterprises building internal AI:** Financial institutions training custom models for customer service; healthcare systems building clinical AI; technology companies building specialized voice interfaces. These customers need domain-specific data that generic vendors cannot provide and are willing to pay a premium for quality and confidentiality.

**Deal characteristics:** These are likely project-based or annual contracts rather than recurring SaaS subscriptions. Deal sizes could range from $50K for a small custom dataset to $1M+ for a comprehensive expert-network engagement with a major lab. Gross margin depends on the ratio of software/process to human labor in each engagement.

---

## 7. Business Model and Pricing

Ocularâs business model is not pure SaaS and should be evaluated differently. The likely revenue streams are:

- **Dataset licensing:** Customers pay for access to existing datasets (like the ASR corpus or conversational datasets). This is the most scalable, highest-margin revenue.
- **Custom data production contracts:** Customers fund a specific data collection and annotation project. Ocular provides project management, quality control, expert network access, and output. This is more services-like but has high customer value and builds proprietary assets.
- **Ongoing data partnership retainers:** For large labs that need continuous data pipeline support for model iteration, Ocular might establish recurring engagements.
- **Open source as lead-gen:** The published ASR dataset drives awareness and inbound interest from labs who then engage for custom work. This is a proven model in the data/infrastructure space.

The challenge: the more custom and expert-heavy the work, the harder it is to scale. Ocular will need to build infrastructure (tooling, quality control pipelines, annotator management systems) that reduces the human overhead per unit of data produced.

---

## 8. Competitive Landscape

**Scale AI:** The dominant player in AI training data services. Massive operation, $7B+ valuation, broad capability. However, Scaleâs strength is scale and breadth — they are not the natural choice for a small, nuanced expert-knowledge encoding engagement. They are not focused on the specific full-duplex conversational dataset niche.

**Appen:** Listed data collection and annotation company. Lost significant market share in recent years. Generally positioned below Scale in quality and specialization.

**Surge AI / Surge HQ:** Quality-focused annotation with emphasis on diverse annotator pools. Not focused on the expert-knowledge or conversational audio niche.

**Prolific:** Research-grade participant recruitment. Academic focus, not commercial AI data production at Ocularâs target scale.

**Mozilla Common Voice:** Community-driven open-source voice dataset. Lacks the cross-lingual, full-duplex, expert-nuance dimensions.

**Specialist competitors to watch:**
- Voxpopuli, VoxLingua: Academic multilingual voice datasets, not commercial.
- Internal data teams at OpenAI, Anthropic: The biggest labs build significant internal data capability and may reduce external spend over time.

The key competitive question for Ocular is whether they can establish 2-3 marquee lab relationships before Scale AI decides this niche is worth pursuing, which would create a reference base that sustains growth.

---

## 9. Expansion Path

**Deeper modality coverage:** Start with audio/speech, expand into vision (expert-annotated medical imaging, manufacturing quality inspection, sports biomechanics), reasoning traces (expert problem-solving steps for STEM, law, medicine), and multi-modal interactions (video plus audio plus annotation).

**Vertical domain depth:** A surgeon performing and annotating a surgical decision-making process is far more valuable than generic data. Build proprietary corpora within medicine, law, finance, and engineering that represent defensible IP.

**Evaluation services:** As AI benchmarking becomes more important (companies need to verify model capability in specific domains), Ocularâs expert network becomes a natural evaluation partner — running expert-human evaluations of model outputs in specialized domains.

**Model development:** Use proprietary data to fine-tune or train specialist models for specific domains, moving from data vendor to AI model licensor. Higher margin, higher defensibility, but also higher capital intensity.

**Geographic expansion of expert network:** Currently strong in English-dominant markets; expand the expert network into Southeast Asia, Latin America, and the Middle East where language/dialect diversity and professional expertise are both underrepresented in existing training data.

---

## 10. What Is Missing from Public Data

- Revenue figures or contract sizes — no disclosed financials; the company is very early and funding details are not public
- Specific customer names — only the description of frontier AI labs and Fortune 100 enterprises is offered; naming even one customer would dramatically validate the business
- Quality of the Expert Network — how many experts are in the network, what is the geographic and domain distribution, and how are they recruited and compensated
- Technical tooling — what is the data annotation infrastructure; is it proprietary or built on existing tools (Label Studio, Labelbox); this determines scalability
- Whether the open-source ASR dataset has generated material inbound interest from labs and whether any of those leads converted to customers
- Competitive displacement events — have they won deals against Scale AI or Appen, and if so, what was the deciding factor
- Founder equity and dilution post-YC — team of 8 at W24 suggests they have hired beyond the founders, implying either significant personal capital or early institutional funding beyond YC

---

## 11. Founder Interview Questions

1. You describe partnering with elite professionals to capture expertise — can you give a concrete example of what that engagement looks like end-to-end: how you recruit the expert, what they actually do in a session, how the output is annotated and quality-controlled, and what you pay them?

2. Who are your current paying customers, and are any of them frontier AI labs? What does a typical contract look like in terms of scope, deliverable, and size?

3. The open-source Multi-Accent English ASR dataset is public — has it generated any meaningful inbound from AI labs or enterprises, and has that open-source presence translated into any commercial relationships?

4. Scale AI has large data operations and a strong enterprise sales team — if they decided tomorrow to pursue the full-duplex conversational dataset niche specifically, what would Ocular have that they could not replicate within 12 months?

5. How do you think about the synthetic data risk: as models get better at generating synthetic training data for themselves, does that compress the market for human-generated data, and how does Ocularâs expert-knowledge focus insulate it from that dynamic?

6. The business model for high-quality custom data production is services-like (labor-intensive, project-by-project). What is your path to making the unit economics feel more like software — and do you envision a world where Ocular licenses a proprietary dataset library rather than producing custom work?

7. Louisâs background at Google NYC in distributed systems and Michaelâs in biomedical engineering is an unusual combination for a data company — what is the technical infrastructure you have built, and does it represent a defensible software layer that competitors would struggle to replicate?

8. Evaluation datasets are mentioned as a product — who is currently paying for AI evaluation services, how large are those contracts, and do you see evaluation as a meaningful standalone business or a complement to the data production work?

9. Building a multilingual dataset across 14+ languages raises significant quality control questions — how do you verify that the Thai or Vietnamese or Arabic content is actually high-quality and culturally authentic, and what does your quality control process look like for languages where you may not have internal fluency?

10. What is the companyâs fundraising status, and what milestones in terms of customer relationships, dataset volume, or revenue would give you enough signal to raise a Series A at a valuation that reflects the expert-network moat you are building?
