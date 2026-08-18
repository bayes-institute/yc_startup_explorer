# Investment Memo: Encord

**Date:** August 2026
**Batch:** YC W21
**Stage:** Growth
**Sector:** AI Infrastructure / Physical AI / Enterprise Software
**Location:** London, UK (offices in San Francisco and New York)
**Total Raised:** $110M
**Team Size:** 150
**YC Partner:** Nicolas Dessaigne

---

## 1. Company Overview

Encord is the data infrastructure layer for physical AI. The company provides an end-to-end platform enabling AI teams to manage, curate, annotate, and align multimodal data spanning video, LiDAR, audio, sensor streams, and text. Over 300 teams rely on Encord, including Woven by Toyota, Skydio, Maxar, AXA, UiPath, and Zipline. Founded in 2021 (YC W21), Encord has scaled to 150 employees and raised $110M, with offices in San Francisco, New York, and London.

The company evolved from a computer vision annotation tool into a full-stack physical AI data platform, encompassing pre-training data collection, curation, annotation, and post-deployment model alignment via RLHF and evaluation workflows.

---

## 2. Problem and Market Opportunity

Physical AI (humanoid robots, autonomous vehicles, smart infrastructure, industrial automation) is the next major computing platform shift. Every production physical AI system is fundamentally data-constrained, requiring massive volumes of precisely labeled, multimodal sensor data. The core problems are:

- **Scale:** Physical AI models require orders of magnitude more data than language-based models. A single robot training run can consume petabytes of sensor data.
- **Multimodality:** No legacy annotation tool handles video, LiDAR, audio, and sensor fusion natively in a single workflow. Teams cobble together incompatible tools, creating labeling lineage gaps and quality failures.
- **Edge cases:** The long tail of rare scenarios is what kills autonomous systems in deployment. Finding them in raw data requires embedding-based semantic search, not manual review.
- **Feedback loops:** Models deployed in production degrade as the world changes. Connecting deployment telemetry back into training pipelines is an unsolved operational challenge for most teams.

The addressable market spans the entire physical AI supply chain. The global autonomous vehicle market alone is projected to exceed $2T by 2035. Robotics and smart infrastructure add comparable scale. Encord sits at the chokepoint: no physical AI system ships without its data being curated and labeled. The data tooling and services market for AI is estimated at $3-5B and growing rapidly as physical AI investments accelerate across automotive, aerospace, logistics, and defense.

---

## 3. Solution and Product

Encord offers four integrated product layers:

**Label and Annotate:** Native support for video frame annotation, LiDAR point cloud labeling, audio segmentation, text classification, and multi-sensor fusion tasks within a single workflow. Label lineage tracking and quality controls are built in for production scale.

**Curate and Collect:** Embedding-based semantic search surfaces rare edge cases and distribution gaps across massive datasets without manual review. A model-in-the-loop curation system flags uncertain or high-value samples. Encord also operates physical data collection facilities and deploys in-field operators for teleoperation.

**Align and Evaluate:** Post-deployment model evaluation via RLHF, rubric-based scoring, and pairwise comparison identifies where AI fails in production and routes failure cases back into training. This closes the deployment feedback loop that most teams currently manage with bespoke scripts.

**Data-as-a-Service:** Expert annotators matched to domain-specific tasks (physical AI, LLMs, medical imaging), managed collection pipelines, and full integration with the software platform. This hybrid model creates a monetizable consumption layer on top of the core SaaS.

The platform is multimodal by design, not adapted from a text or 2D image tool. This architectural difference means customers do not compromise on labeling fidelity for any sensor modality.

---

## 4. Business Model

Encord operates a hybrid SaaS and Data-as-a-Service model:

- **Platform subscription:** Enterprise SaaS contracts priced on data volume, seat count, or a combination.
- **Annotation services:** Managed human annotation delivered by Encord's vetted domain expert network. Revenue scales with annotation volume.
- **Collection services:** Physical data collection via in-field operators and teleoperation facilities. A capital-intensive service with high margins once facilities are amortized.

The hybrid model creates compounding revenue: platform contracts drive annotation service volume, and annotation data stored on the platform deepens lock-in. Customers like UiPath have grown their datasets 10x on the platform. Enterprise contract values are likely $250K-$2M+ annually.

---

## 5. Traction and Milestones

- **300+ enterprise customers** including Toyota (Woven by Toyota), Skydio, Maxar, AXA, UiPath, Zipline
- **$110M raised** in total, most recently disclosed in August 2024 (TechCrunch)
- **150 employees** scaling across San Francisco, New York, and London
- **58 open job postings** indicating active, aggressive hiring
- Named among 10 Most Advanced Medical Imaging Solution Providers in 2022
- Coverage in TechCrunch, VentureBeat, and Business Insider
- UiPath case study: 10x dataset growth, measurable model accuracy improvements in table extraction

The customer list spans physical AI (Toyota, Skydio, Maxar, Zipline), enterprise automation (UiPath), and insurance and satellite (AXA, Maxar), demonstrating cross-vertical adoption.

---

## 6. Competitive Landscape

| Competitor | Strength | Encord Advantage |
|---|---|---|
| Scale AI | Large annotation workforce, strong brand | Encord is software-first; Scale is services-heavy |
| Labelbox | Mature annotation platform, enterprise deals | Encord is multimodal and physical AI native; Labelbox is 2D-image first |
| Roboflow | Developer-friendly, computer vision | Encord targets larger enterprises with more complex modalities |
| V7 Labs | Strong video annotation | Encord has broader modality coverage plus curation and eval |
| CVAT (open source) | Free | No managed services, no enterprise support, no curation or eval |
| Kili Technology | EU-focused, annotation quality tools | Encord has physical AI collection capabilities |

Encord's primary differentiation is being the only end-to-end data infrastructure partner for physical AI. The combination of software and managed services creates a defensible moat that pure-software competitors cannot easily replicate. The primary competitive risk is Scale AI, which has substantial resources and is expanding from annotation services into platform software.

---

## 7. Team Assessment

**Eric Landau (Co-Founder and CEO):** SM Applied Physics from Harvard, MS Electrical Engineering and BS Physics from Stanford. Former Senior Quantitative Researcher at DRW. His quantitative finance background signals extreme rigor around data quality, reproducibility, and system reliability, all critical in AI training pipelines.

**Ulrik Stig Hansen (Co-Founder and President):** Background in engineering and product. The co-CEO/President structure suggests a clear division: Landau leads technical strategy and external narrative while Hansen runs operations and go-to-market.

The combination of elite quantitative research and enterprise product execution is a strong profile for this market. YC partner Nicolas Dessaigne (Algolia co-founder) brings relevant enterprise SaaS scaling experience. At 150 employees after five years with $110M raised, Encord is at an inflection point: large enough to serve enterprise accounts at scale but still agile enough to compete on product velocity.

---

## 8. Technology and Moat

**Data accumulation:** Customer datasets stored on the platform create switching costs. Once annotations, curation decisions, and model evaluations are embedded in Encord's workflow, migrating is expensive and disruptive.

**Multimodal-native architecture:** Building natively for video, LiDAR, audio, and sensor fusion is a significant engineering achievement that competitors cannot replicate by adapting existing 2D annotation tools.

**Physical collection infrastructure:** Operating teleoperation facilities and an in-field operator network is a capital-intensive operational moat that competitors cannot replicate quickly.

**Embedding-based curation:** Using model embeddings to semantically search petabytes of sensor data for edge cases creates measurable value in training outcomes, not just annotation throughput.

**Expert annotator network:** Domain specialist networks for physical AI, medical imaging, and LLMs take time to build and vet. This is a supply-side moat for the services business.

---

## 9. Risks and Mitigations

**Risk 1: Scale AI enters the physical AI software platform market aggressively.** Scale is well-funded and has relationships with many of Encord's target customers. Mitigation: Encord's head start in multimodal-native tooling and physical collection infrastructure gives a 2-3 year product lead. Customer switching costs are high once workflows are embedded.

**Risk 2: Foundation model providers begin offering data tooling as part of training partnerships.** If hyperscalers bundle annotation and curation with compute access, Encord's customers may shift. Mitigation: These providers lack operational expertise and annotator networks. They are more likely to partner with Encord than compete directly.

**Risk 3: Physical AI development timelines slip.** If autonomous vehicles and humanoid robots commercialize more slowly than expected, the addressable market grows more slowly. Mitigation: Encord serves 300+ teams across multiple verticals, reducing single-vertical dependence.

**Risk 4: Commoditization of annotation via AI models.** Auto-labeling via foundation models is reducing the cost of human annotation. Mitigation: The strategic shift from annotation tool to data quality platform means curation, alignment, and evaluation are harder to commoditize than raw labeling.

**Risk 5: International expansion complexity.** Operating across three major offices adds coordination cost. Mitigation: With 150 employees and $110M raised, Encord has the operational scale to manage distributed teams effectively.

---

## 10. Investment Thesis

Physical AI is the defining infrastructure buildout of the next decade. Every autonomous vehicle, humanoid robot, and smart infrastructure deployment requires a data layer to train, validate, and continuously improve its AI. Encord has built the only end-to-end platform purpose-built for this requirement.

The architecture is multimodal by design, not adaptation. The addition of managed collection facilities and domain expert annotation networks creates a hybrid SaaS/services business with compounding revenue and deepening customer lock-in. With 300+ enterprise customers, $110M raised, and 150 employees, Encord is past proof-of-concept and into a growth phase that few AI infrastructure companies have reached. A $1B+ outcome is plausible if Encord captures even 5% of data tooling and services spend across automotive, robotics, aerospace, and defense markets over the next five years.

---

## 11. Recommendation

**Verdict: Strong consideration for follow-on or lead at the next round.**

Encord is one of the most mature, differentiated companies in the YC portfolio at this stage. The combination of enterprise traction, multimodal-native product architecture, physical collection infrastructure, and the inevitable scale of physical AI investment makes this a high-conviction opportunity. Recommended next step: deep customer reference calls with 3-5 enterprise accounts to validate contract values, renewal rates, and expansion within accounts. Request current ARR, net revenue retention, and pipeline data before committing.

---

## 10 Founder Questions

1. **What is your current ARR and net revenue retention rate?** The 300+ customer count is impressive. We want to understand whether customers are expanding or churning after initial contracts.

2. **How do you think about the competitive threat from Scale AI specifically?** Scale has significant operational capacity and capital. Where have you competed head-to-head, and what has determined the outcome?

3. **What is your unit economics model on the Data-as-a-Service side?** Managed annotation and collection services involve human labor and facility costs. At what volume does services margin converge to software-equivalent margins?

4. **How is your physical collection infrastructure differentiated from what customers could build themselves?** Toyota and Skydio have large in-house data teams. Why would they outsource collection to Encord rather than operate their own facilities?

5. **What is the strategic plan for auto-labeling as foundation models improve?** If AI-assisted annotation continues to commoditize the human annotation layer, how does your revenue model evolve? What percentage of current annotation revenue is at risk within 3 years?

6. **How do you win at the CTO and VP of AI Engineering level vs. the procurement level?** What is your sales motion, and how long is the average enterprise sales cycle?

7. **What is your model for the London-SF-NY tri-office structure?** Where does product, engineering, and GTM primarily sit? Are there efficiency trade-offs at 150 employees?

8. **What verticals beyond automotive and robotics are you prioritizing for 2026-2027?** Which verticals have the highest ACV potential, and where are you allocating GTM resources?

9. **Have you had conversations with defense primes or government agencies as customers?** Given your satellite and infrastructure customer base, this seems like a natural expansion.

10. **What would make you consider an acquisition by a hyperscaler vs. continuing to build an independent company?** What is the long-term vision: IPO, strategic exit, or building the dominant independent data infrastructure platform for physical AI?