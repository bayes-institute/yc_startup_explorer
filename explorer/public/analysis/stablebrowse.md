# Investment Memo: StableBrowse

**Company:** StableBrowse (stablebrowse.ai)
**Batch:** P26 (YC Spring 2026)
**Stage:** Pre-seed / earliest stage
**Team Size:** 3
**Location:** San Francisco, CA
**Sector:** Artificial Intelligence, Data Infrastructure, API

---

## 1. Industry Reality and Underlying Pain

The fundamental constraint on frontier AI model development has shifted from compute to data. The data wall -- the exhaustion of high-quality, publicly available training corpora -- is now the primary bottleneck that determines whether a given training run produces a model that is meaningfully better than its predecessor. Common Crawl, Wikipedia, arXiv, GitHub, and the other standard corpora that powered the first generation of large language models are effectively saturated: every major lab has trained on them repeatedly, and incremental returns from running the same data again are minimal. Synthetic data, the leading proposed alternative, suffers from a known collapse problem -- models trained primarily on their own outputs or outputs of similar models regress toward a mean, losing diversity and developing systematic errors at the tail of the distribution.

What remains is a genuinely hard problem: finding, acquiring, labeling, and structuring the real-world data that frontier labs need but cannot easily get. This is data that is long-tail (narrow domains, sparse coverage), gated (behind access controls, institutional relationships, or physical collection requirements), ephemeral (exists briefly and is not archived), or simply never written down (embodied knowledge, tacit expertise, real-world process traces). The labs that can access this data will build better models; the labs that cannot will plateau.

The commercial implications are significant: frontier model training is a multi-billion-dollar activity, and the marginal value of a meaningful capability improvement -- one that allows a lab to maintain or extend its technical lead -- is enormous. The company that supplies the data enabling that improvement captures a small share of a very large value creation event.

---

## 2. Why This Problem Deserves a Company Now

The exhaustion of standard training corpora is not hypothetical -- it is a conclusion that multiple frontier lab research teams have reached independently and that is reflected in the growing investment in data partnerships, synthetic data research, and novel data collection programs. The transition from the scale-up-compute-and-data era to the find-the-right-data era has happened in roughly 2024-2025.

Several forces make this the right moment to build the supply side of this market. First, the labs have the budget: the compute and talent investment in frontier training is measured in hundreds of millions to billions of dollars per run, and data spend at even 1-5% of that represents a substantial market. Second, the labs have the need: they are actively seeking data partners rather than building all data pipelines internally. Third, collection methods have improved -- multimodal capture, expert annotation pipelines, and provenance tracking have all advanced to the point where a small team can execute data collection and curation at meaningful scale with the right processes.

StableBrowse's YC launch title -- Browser Layer For AI Agents -- suggests the company may have explored or is exploring a complementary angle: structured browser data from AI agent interactions (agent trajectories, tool use, web navigation) as a training signal for improving agent capabilities. This is a distinct and potentially highly valuable data category that is extremely difficult to collect at scale.

---

## 3. What Customers Did Before

Frontier AI labs have historically addressed the data problem through several mechanisms:

- **First-party data collection:** Investing in proprietary data pipelines (RLHF annotation teams, contractor networks, partnership deals with content publishers). OpenAI's partnership with media companies, Google's deals with Reddit, and Anthropic's proprietary annotation pipelines represent the scale of investment required.
- **Data brokers and aggregators:** Companies like Scale AI have built large annotation and data pipeline businesses serving AI labs, but Scale operates primarily in the annotation and evaluation space rather than in raw data sourcing for novel domains.
- **Research partnerships:** Labs partner with universities, hospitals, government agencies, and research institutions to access domain-specific data -- a high-friction, slow-moving process that does not scale easily.
- **Synthetic data generation:** Training models to generate training data -- increasingly recognized as insufficient for pushing the frontier, and actively harmful in concentration.
- **Web scraping at scale:** The original playbook that is now yielding diminishing returns as the common corpus is exhausted and legal restrictions limit new collection.

None of these approaches systematically addresses the need for hard-to-find, real-world, long-tail data across novel domains. StableBrowse is positioning to fill that gap.

---

## 4. Product Mechanics

StableBrowse operates in three stages described on their website:

**Sourcing:** Finding data that scrapers cannot reach -- long-tail, gated, ephemeral, or offline data that exists in the world but has not been digitized or made accessible. The company's description suggests physical collection, institutional access, and domain-specialist networks are part of the sourcing strategy, not just web crawling.

**Labeling:** Expert annotation using domain specialists and model-assisted pipelines, with cross-checking for inter-annotator agreement. The emphasis on people who know the domain rather than generic annotator pools is a quality positioning choice.

**Enrichment:** Structuring raw data into training-grade format -- deduplication, format standardization, verification, and provenance tagging. Every record is delivered with a chain of custody traceable back to its source.

The specific data categories StableBrowse describes include: internal enterprise data (tickets, documents, process traces), first-person multimodal capture (RGB video, gaze, audio, depth, IMU motion, hand pose), agent trajectories from production workflows, and gameplay tasks and trajectories. This is a diverse portfolio spanning embodied AI, enterprise AI, and agentic AI training needs -- suggesting the team is building bespoke datasets on demand rather than productizing a single data type.

The co-founder's published research (MDD, ICCV 2025 Outstanding Paper Award) -- a benchmark multimodal dataset of 620 minutes of professional motion-capture data with music synchronization and fine-grained natural-language descriptions -- demonstrates prior art in the hardest part of this problem: collecting and annotating data that is technically demanding, requires physical infrastructure, and demands domain expertise.

---

## 5. Key Wedge and Differentiation

The primary wedge is the ability to collect data that is physically and logistically difficult to obtain. The MDD dataset is illustrative: 620 minutes of professional motion-capture, synchronized with music, annotated with 10,000+ natural-language descriptions of spatial relationships, body movement, and rhythm. This is not something a web scraper produces. It required recruiting professional dancers, operating motion-capture equipment, composing a music library, and building an annotation pipeline for a highly specialized domain. The team that produced an ICCV Outstanding Paper for this dataset has demonstrated capability to execute difficult multimodal data collection.

The secondary wedge is provenance. As regulatory and legal pressure on training data grows (copyright litigation, EU AI Act data requirements, US litigation from publishers and authors), the ability to deliver data with a complete chain of custody is an increasingly valuable compliance feature. Scale AI has invested heavily in this; StableBrowse appears to be building it from the ground up as a design principle.

The third potential wedge is agent trajectory data. If the company's original Browser Layer for AI Agents concept involves capturing real agent trajectories -- decisions made by AI agents in production environments, with real tools and real stakes -- this is among the most difficult training data to synthesize and among the most valuable for training the next generation of agentic AI systems.

---

## 6. Customer Profile

The primary customer is a frontier AI lab or a well-funded AI company running serious training programs. In practice, this means a small number of very large customers: Anthropic, Google DeepMind, OpenAI, Meta AI, Mistral, and a handful of others running or aspiring to run frontier training. The secondary tier includes companies building specialized models in narrow domains (medical AI, legal AI, defense, robotics, enterprise) that need domain-specific training data not available in general corpora.

The customer acquisition strategy is necessarily relationship-driven: frontier labs have small, senior research teams making data procurement decisions, and trust in the data supplier's quality and provenance practices is paramount. The YC network and the co-founder's published research are both credibility signals that open doors in this environment.

---

## 7. Business Model and Pricing

No pricing information is publicly available. The likely model is a combination of:

- **Custom dataset contracts:** One-time or recurring contracts with a specific lab for a defined dataset, priced based on data volume, annotation complexity, and exclusivity. Prices for frontier-grade datasets can range from tens of thousands to millions of dollars per dataset.
- **Ongoing data supply agreements:** Recurring revenue from labs that need continuous data pipeline operations for a specific domain.
- **Exclusivity premiums:** Labs may pay a premium for exclusive access to a dataset that no other lab can access, since the competitive value of proprietary training data is high.

The business model is inherently lumpy and services-heavy at this stage, which is typical for data supply businesses early in their lifecycle. Scale AI started similarly before building a productized platform. StableBrowse may follow a similar arc if the frontier data market develops into a more standardized supply chain.

---

## 8. Competitive Landscape

**Direct competitors:**

- **Scale AI:** The dominant player in AI data services, with extensive annotation infrastructure, a large contractor network, and established relationships with all major frontier labs. Scale operates primarily in evaluation and RLHF annotation, and is expanding into data curation -- it is the most formidable potential competitor if it moves aggressively into novel data collection.
- **Appen / Lionbridge (Telus International):** Legacy annotation companies that have struggled to keep up with the quality requirements of frontier model training. Less of a threat in the hard-to-find data category.
- **Surge AI / Invisible Technologies:** Annotation platforms primarily focused on RLHF and instruction-following data; less focused on novel domain data collection.

**Indirect competitors:**

- **First-party lab data teams:** Every major lab has internal data engineering teams. The question is whether it is more efficient to outsource hard-to-find data collection to a specialist or to staff it internally.
- **Academic research groups:** For domain-specific data (medical imaging, motion capture, robotics), academic labs sometimes supply or co-create datasets. However, academic timelines and publication requirements often conflict with commercial data supply needs.

StableBrowse's differentiation from Scale AI is specificity and difficulty: they are targeting data that is too hard to collect at scale for a generalist platform, not the commoditized annotation and labeling work that Scale has systematized.

---

## 9. Expansion Path

1. **Establish as a trusted supplier for one or two frontier labs:** Win one or two flagship dataset contracts with top-tier labs, deliver with high quality and provenance, and build the reference customers that open the next tier of relationships.

2. **Systematize the pipeline for specific data categories:** Agent trajectory data, multimodal first-person capture, and enterprise process traces are each repeatable collection categories. Building efficient pipelines for each reduces the per-dataset cost and increases margin over time.

3. **Expand the catalog:** As the collection infrastructure matures, StableBrowse can build a catalog of pre-collected datasets across domains, moving from pure bespoke to a hybrid bespoke/catalog model that improves capital efficiency.

4. **Leverage the provenance infrastructure as a regulatory moat:** As data regulations tighten (EU AI Act, US copyright litigation settlements requiring training data disclosure), the provenance layer becomes a compliance product that labs need regardless of where they source data from.

5. **Productize the evaluation layer:** The annotation and cross-checking infrastructure needed to produce training-grade data is also the infrastructure needed to produce evaluation benchmarks. Labs that trust StableBrowse to label training data may also trust them to build evaluation sets.

---

## 10. What Is Missing from Public Data

- **Customer relationships:** No disclosed customers or partnerships. At this stage (P26, Spring 2026), the company may be pre-revenue or very early revenue. Whether they have a signed deal with a frontier lab is the most critical unknown.
- **Data categories prioritized:** The website lists many possible data types (enterprise traces, first-person multimodal, agent trajectories, gameplay). It is unclear which the team is actually executing on versus exploring.
- **Revenue model specifics:** No pricing, no contract structure, no indication of deal size or pipeline.
- **Team capabilities beyond founders:** Three founders, all ex-Amazon, with one demonstrating research publication excellence. Whether the team has the operational and logistics capabilities required for physical data collection at scale is unknown.
- **Browser Layer for AI Agents tension:** The YC launch title (StableBrowse -- Browser Layer For AI Agents) does not match the current website positioning (hard-to-find real-world data for frontier training runs). This may represent an ongoing pivot, a dual product line, or a prior positioning that was abandoned. Understanding which framing reflects the actual business is essential.
- **Competitive position vs. Scale AI:** Scale AI has enormous resources, lab relationships, and infrastructure. Why StableBrowse wins in deals where Scale AI is also competing is the central question for the business.

---

## 11. Founder Interview Questions

1. Your YC launch was titled Browser Layer for AI Agents but your website now positions around hard-to-find real-world data for frontier training runs. Are these the same product, a pivot, or two different products -- and which is generating customer interest today?

2. You have signed a contract with or are in serious discussions with which frontier labs, and what does the data they need from you look like?

3. The MDD motion-capture dataset was an extraordinary research effort requiring professional dancers, motion-capture equipment, and 10,000+ expert annotations. How does StableBrowse make that kind of physically complex data collection economically viable as a commercial product?

4. Scale AI has significant resources, established lab relationships, and is expanding into data curation. When a frontier lab is choosing between Scale AI and StableBrowse for a data contract, what is the specific reason they choose you?

5. What does the cost structure look like for a typical dataset -- what proportion is collection logistics, what is annotation labor, and what is the enrichment/provenance layer -- and what gross margins do you expect at scale?

6. All three founders are ex-Amazon. What specific Amazon experience is most relevant to building a data supply business for AI labs -- is it logistics/operations, data infrastructure, or something else?

7. The provenance requirement is becoming increasingly important legally and regulatorily. Do you have a legal strategy around copyright, consent, and data rights for the types of data you collect, and have you had legal review of the collection methods you use?

8. Agent trajectory data -- real decisions made by AI agents in production workflows -- is potentially among the most valuable and difficult data to collect. Are you capturing this at any scale today, and what is the mechanism for acquiring it?

9. What is the realistic TAM for hard-to-find frontier training data, and how do you think about your share of that market over a five-year horizon given that only a handful of companies run frontier training runs?

10. If a frontier lab wanted to replicate what you do internally -- hire a team, build the collection and annotation pipeline -- what would prevent them from doing so, and why is it more efficient for them to buy from you than to build in-house?
