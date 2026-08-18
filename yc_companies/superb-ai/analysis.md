# Investment Memo: Superb AI

**Batch:** YC W19
**Stage:** Growth
**Location:** Seoul, South Korea
**Team Size:** 65
**Website:** https://www.superb-ai.com

---

## 1. Industry Reality and Underlying Pain

Computer vision AI for physical industries operates in an environment categorically different from consumer AI or knowledge-work AI. The training data is harder to collect (you cannot scrape the physical world), the failure modes are more consequential (a misclassified fire alarm or a missed pipe-welding defect has physical consequences), and the operational environment -- factory floors, construction sites, warehouses, security systems -- is hostile to fragile models trained on clean benchmark datasets.

The core pain is the data problem: industrial AI teams consistently lack sufficient labeled data of the specific failure modes they care about. A fire safety company cannot wait for fires to happen to collect training data. A dental AI company cannot create a large enough dataset of rare pathologies from clinical practice alone. A manufacturing company needs defect data from its own specific production line, which differs from any off-the-shelf benchmark. This data scarcity creates a performance ceiling that no amount of compute or model architecture can overcome without better data.

The secondary pain is operational fragmentation. Enterprise organizations trying to build computer vision AI face a disjointed stack: one vendor for annotation, another for curation, another for model training, another for deployment, another for monitoring. Each handoff between systems requires data transformation, introduces latency, and creates attribution confusion when model performance degrades in production.

---

## 2. Why This Problem Deserves a Company Now

Three converging trends make this the right moment. First, physical AI -- AI that operates in and on the physical world rather than purely in software -- has become the next major frontier after language AI. NVIDIA, Hyundai, and other major industrial players are investing heavily, creating demand for software infrastructure that can actually deliver production-ready physical AI applications.

Second, synthetic data generation has reached sufficient quality to meaningfully augment scarce real-world datasets. A fire detection model that needs diverse fire scenarios can now be trained on AI-generated fire data rather than waiting years for real incident footage. Superb AI's documented customer results (76% false-alarm rate reduction, 64% faster detection time from synthetic data augmentation) are evidence that this approach works in production.

Third, the regulatory and certification environment for industrial AI is hardening. Korea's K-AI national standards, CVPR benchmarks, and enterprise certification requirements mean that industrial AI buyers increasingly need vendors who can provide compliance documentation, performance benchmarks, and audit trails -- not just raw model accuracy.

---

## 3. What Customers Did Before

Before Superb AI, industrial AI teams building computer vision models relied on:
- Manual annotation by in-house teams or outsourced to annotation firms (Scale AI, Labelbox) -- expensive, slow, and disconnected from model training
- Generic benchmark datasets (COCO, ImageNet) that do not reflect real production environments
- Collecting and waiting for real-world incident data, which is slow and often impossible for rare failure modes
- Custom Python scripts and MLflow workflows to stitch together the annotation, training, and deployment pipeline
- Traditional computer vision approaches (OpenCV, rule-based inspection systems) that are brittle to lighting variation, camera angle, and production line changes

The Superb AI customer base spans fire safety, dental AI, pipe-welding inspection, and security systems -- all domains where real-world failure mode data is scarce, expensive to collect, and critical to model accuracy.

---

## 4. Product Mechanics

Superb AI operates as an end-to-end platform (branded as "Superb Platform") covering the full ML lifecycle for computer vision:

**Data layer:**
- AI-assisted annotation with human review workflows (role-based access, per-worker productivity reporting)
- Real-time data upload and collaborative review between domain specialists and AI engineers
- Synthetic data generation using generative AI to augment datasets with scenarios that are scarce, dangerous, or impossible to collect organically

**Model layer:**
- Model training with the platform managing the MLOps workflow
- Proprietary technology filed across five jurisdictions (suggesting genuine IP in the training or synthetic generation pipeline)
- Active research presence (CVPR 2026 win referenced)

**Deployment and operations layer:**
- Model deployment to production environments
- Model retraining workflows (documented in the pipe-welding defect use case)
- Performance monitoring in the physical deployment environment

The platform is positioned as a collaboration tool where domain experts (dental specialists, safety engineers, manufacturing QA teams) can work alongside AI engineers without requiring deep ML expertise to contribute domain knowledge. This democratization of domain expertise is the right framing for industrial AI where the bottleneck is often getting domain knowledge into the model, not the AI engineering itself.

---

## 5. Key Wedge and Differentiation

The wedge is data annotation -- specifically AI-assisted annotation with proprietary automation that reduces the human labor required per labeled example. Once a customer is using Superb for annotation, migrating to a different annotation platform requires re-exporting data, reformatting, and rebuilding workflows. Annotation is sticky.

The deeper differentiation is the synthetic data generation capability. This is the technical asset most difficult to replicate: generating high-quality synthetic data that actually improves model performance on real-world tasks requires domain expertise, proprietary generative models, and real-world feedback loops to calibrate the synthetic distribution. The documented result -- 76% false-alarm rate reduction through synthetic data augmentation for fire detection -- is a strong proof point.

The institutional positioning is differentiating in the Korean and Southeast Asian market: Korea's official K-AI national representative, NVIDIA's only Physical AI partner in Korea, AWS Rising Star Partner of the Year, and CVPR 2026 winner. These credentials matter for enterprise procurement in markets where government certification and partnership with major platforms are table-stakes trust signals.

The Series C from Doosan and Hyundai (announced October 2024) represents more than capital -- it is strategic validation from two of Korea's largest industrial conglomerates who are potential customers and distribution partners in heavy industry, automotive, and manufacturing.

---

## 6. Customer Profile

**Primary:** Enterprise industrial companies with computer vision AI initiatives in manufacturing, safety, quality control, and security. Fortune Global 500 companies are referenced as customers. The Korean industrial conglomerate investor base (Doosan, Hyundai) suggests strong traction in Korean heavy industry.

**Secondary:** Healthcare and medical device companies building AI on imaging data (dental, radiology, pathology). These customers have similar data annotation needs and similar sensitivity to model accuracy.

**Geographic concentration:** Korea appears to be the primary market, with global expansion ambitions signaled by the international IP filings and CVPR academic presence.

---

## 7. Business Model and Pricing

Pricing is not publicly disclosed. Based on comparable MLOps/DataOps platforms, the likely model is:
- Per-seat or per-project for the annotation and curation platform
- Compute-based pricing for model training and deployment
- Professional services for enterprise customers with complex integration requirements

The Fortune Global 500 customer base suggests ACV in the six-to-seven figure range for major accounts. The 65-person team (including engineering, research, and likely a significant services component) implies meaningful revenue is required to sustain operations.

Series C from Doosan and Hyundai suggests the company has moved well past early revenue stages, though the specific ARR is not disclosed.

---

## 8. Competitive Landscape

- **Scale AI**: The largest data labeling platform globally. Strong in automotive and defense. Not specifically differentiated for industrial AI or synthetic data generation.
- **Labelbox**: ML data platform with annotation, curation, and model training. Strong in enterprise North America. Less physically-focused than Superb AI.
- **Roboflow**: Developer-friendly computer vision platform. Strong in the developer and SMB segment; less suited to enterprise industrial requirements.
- **Landing AI (Andrew Ng)**: Industrial visual inspection AI. Directly competitive in manufacturing and quality control. Strong brand but smaller organization.
- **Cognex, Keyence**: Traditional industrial machine vision vendors. Hardware-first, rule-based systems. Losing ground to AI-based approaches but have deep OEM relationships.
- **NVIDIA Metropolis**: NVIDIA's platform for edge AI in physical spaces. A potential channel partner given the existing NVIDIA Korea partnership but also a potential competitive threat if NVIDIA builds a full-stack platform.

The Korean market positioning is a defensible home turf. Superb AI has institutional relationships (Doosan, Hyundai, K-AI), local enterprise trust, and Korean-language domain expertise that global platforms cannot easily replicate.

---

## 9. Expansion Path

1. **Physical AI agent platform**: The company is already moving in this direction -- the website explicitly references "Physical AI agent done right" and "Vision Intelligence for the Physical World." The platform evolves from annotation and training tools to fully autonomous AI agents operating in physical environments.
2. **Global enterprise expansion**: Japanese, Southeast Asian, and European heavy industrial markets have similar needs and similar trust requirements (certification, compliance, partnership with established names).
3. **Automotive and ADAS**: Hyundai as a strategic investor creates a potential pathway into automotive AI development where data quality and synthetic augmentation are critical.
4. **Model marketplace**: A marketplace where fine-tuned domain-specific computer vision models (fire detection, dental pathology, weld inspection) can be licensed to other organizations would create recurring revenue with near-zero marginal cost.
5. **Data flywheel**: As Superb AI processes more industrial data across customers, the platform learns what synthetic augmentation works for each domain. This becomes a compounding competitive advantage as the synthetic data library grows.

---

## 10. What Is Missing from Public Data

- Revenue and ARR are not disclosed. The Series C from Doosan and Hyundai (amount undisclosed) and 65-person team suggest meaningful scale, but exact figures are unavailable.
- The company pivoted its narrative significantly -- earlier positioning as a computer vision MLOps platform has shifted to "Physical AI agent" and "Vision Intelligence for the Physical World." Understanding the product continuity vs. a genuine product pivot is important.
- International (non-Korean) customer concentration is unclear. The public customer evidence is Korea-centric; the global ambition requires understanding whether the platform has meaningful revenue outside Korea.
- Founder backgrounds outside of Hyun Kim (CEO) are sparse. Moonsu Cha, Jonghyuk Lee, and Jungkwon Lee have minimal public profiles. Understanding the technical leadership behind the proprietary technology and CVPR research is important.
- The synthetic data generation technology is the key differentiator, but no technical details, accuracy benchmarks, or independent validation of the results are publicly available.
- Gross margin structure is unknown. Enterprise MLOps with a significant professional services component can have depressed gross margins. Understanding the software-vs-services revenue split is critical for evaluating business quality.

---

## 11. Founder Interview Questions

1. You pivoted the company narrative from computer vision MLOps to Physical AI agent. Is this a reframing of the same product, or has the actual product roadmap changed materially? What specifically is the Physical AI agent product, and is it in production with customers?

2. The Doosan and Hyundai Series C is strategically significant. Are they customers, or purely financial investors? If they are customers, what are they building with Superb AI, and how does that inform the product roadmap?

3. Synthetic data generation is the most defensible technical differentiator you describe. Can you walk me through the technical architecture -- how does the generative pipeline work, how do you validate that synthetic data actually transfers to real-world performance, and how many domain verticals does it currently support with validated results?

4. The Forbes article referenced a Series C but did not disclose the amount. What was the round size, what is the current ARR, and what does the unit economics look like on a per-customer basis -- specifically gross margin and payback period?

5. Korea is clearly your home market. What percentage of revenue is currently from Korea vs. international, and what is the go-to-market motion for North American or European enterprise customers who do not have the K-AI certification or Hyundai relationship as a trust proxy?

6. You have proprietary technology filed across five jurisdictions. What specifically is patented -- the annotation automation, the synthetic data pipeline, the model architecture, or the deployment infrastructure?

7. The CVPR 2026 win is notable academic validation. What was the specific contribution -- a new model architecture, a dataset, or a benchmark result? How does the research translate to competitive advantage in the commercial product?

8. Landing AI (Andrew Ng) is competing directly in industrial visual inspection. How do you win against them in a head-to-head evaluation at a Fortune Global 500 manufacturer?

9. The product serves Fortune Global 500 companies. What does the enterprise procurement process look like -- what compliance certifications do you need, how long does a typical sales cycle take, and what is the typical NRR from your enterprise accounts?

10. The four co-founders have been working together since 2018. How do you manage the co-founder dynamic at 65 people -- what are the specific domains of ownership for each founder, and have there been any significant disagreements about strategic direction that you can share?
