# Investment Memo: Segmed
**YC Batch:** W20 | **Stage:** Series A | **Sector:** Health Tech / Medical AI Data
**Analyst Date:** August 2026 | **Status:** Active

---

## 1. Executive Summary

Segmed is building the critical data infrastructure layer for healthcare AI: a licensed, de-identified medical imaging data marketplace serving life sciences R&D, medical device AI developers, and clinical researchers. The company has raised $15.6M in total funding (including a $10.4M Series A led by iGan Partners with Advocate Health as strategic co-investor in September 2024) and operates a 32-person team out of San Francisco. Segmed occupies a structurally defensible niche -- the supply of regulatory-grade, de-identified imaging data is constrained by complex privacy law and institutional relationships, creating high barriers to replication. With healthcare AI investment accelerating and FDA regulatory requirements demanding robust training and validation datasets, Segmed is positioned at the nexus of two durable tailwinds.

**Recommendation: Watchlist -- strong long-term thesis; monitor revenue velocity and enterprise pipeline post-Series A.**

---

## 2. Company Overview

| Attribute | Detail |
|---|---|
| Founded | 2019 |
| HQ | San Francisco, CA |
| YC Batch | W20 |
| Team Size | 32 |
| Total Funding | ~$15.6M ($5.2M Seed Jan 2023 + $10.4M Series A Sep 2024) |
| Lead Investors | iGan Partners, Advocate Health (strategic) |
| Website | segmed.ai |

Segmed operates Openda, a proprietary data platform aggregating millions of diagnostic-grade medical images (CT, MRI, X-ray, pathology) from a global network of healthcare providers. Data is de-identified to HIPAA Safe Harbor and Expert Determination standards, curated to FDA/CE regulatory grade, and delivered via subscription and dataset licensing. Customer examples: RadUnity (FDA clearance), NeuroCare.AI (FDA performance testing).

---

## 3. Problem & Market Opportunity

Developing AI for healthcare requires large, diverse, high-quality imaging datasets with documented provenance. Acquiring such data is extraordinarily difficult: HIPAA/GDPR compliance, institutional data governance, IRB protocols, varying DICOM formats, and fragmented data silos across thousands of hospitals create 12-24 month procurement cycles for even well-resourced organizations. Most healthcare AI companies are severely data-constrained, limiting model generalizability and delaying FDA submissions.

Market size:
- **Healthcare AI Market:** $45B+ globally, growing at 45%+ CAGR
- **Real-World Data/Evidence Market:** $2.2B in 2023, projected $7B+ by 2030
- **Medical Imaging AI Training Data:** $500M-$1B annual enterprise spend, growing as FDA AI device clearances accelerate (1,000+ AI-enabled 510(k) clearances to date)

Every FDA 510(k) for an AI-enabled medical device requires training and validation data with documented provenance and de-identification. Segmed is positioned on this critical path.

---

## 4. Solution & Product

Segmed aggregates imaging data from healthcare provider networks under data sharing agreements, performs de-identification and quality curation centrally, and delivers fit-for-purpose datasets through a SaaS platform. Customers query specific clinical indications, imaging modalities, manufacturers, and demographics and receive curated datasets in days rather than years.

Key capabilities:
- **Openda Platform:** Query, filter, and license imaging studies by clinical indication, modality, demographics, and manufacturer
- **Data De-Identification:** Automated PHI removal meeting HIPAA Safe Harbor and Expert Determination standards
- **Regulatory-Grade Curation:** Datasets structured for FDA/CE submission packages
- **Longitudinal Disease Data:** Repeated imaging for the same patient condition over time -- critical for disease progression models
- **Multimodal Support:** Cross-modality dataset assembly for multimodal AI training

---

## 5. Business Model & Traction

1. **Subscription (Openda Platform):** Annual SaaS contracts for database access, query tools, and analytics. Priced per seat or by study volume.
2. **Dataset Licensing:** Custom curation and licensing of bespoke datasets for FDA regulatory packages or clinical trial imaging endpoints. Higher-margin, project-based revenue.

Gross margins should be high once the provider network is established -- data delivery is near-zero marginal cost. Healthcare providers receive a revenue share, incentivizing participation. Network effects compound: each additional provider increases dataset diversity and platform value.

**Traction signals:**
- Named enterprise customers with documented regulatory outcomes: RadUnity (FDA clearance), NeuroCare.AI (FDA performance testing)
- Lung cancer AI researchers validated models "at a scale previously out of reach"
- $5.2M Seed (Jan 2023) to $10.4M Series A (Sep 2024) in 20 months -- consistent capital raises signal commercial validation
- 32 employees -- lean for Series A, implying capital efficiency
- Advocate Health strategic investment: one of the largest US hospital systems validating the product

---

## 6. Competitive Landscape

| Competitor | Positioning | Segmed Advantage |
|---|---|---|
| IQVIA / Veeva | Claims-based RWD, trial management | Segmed is imaging-first; claims data lacks visual diagnostic content |
| Medidata | Clinical trial operations | Segmed targets discovery and AI training, not trial execution |
| Scale AI / Roboflow | General computer vision data | No regulatory-grade healthcare curation or institutional provider network |
| MD.ai / Flywheel | Annotation platforms | Annotation tooling only; Segmed provides the underlying data supply and legal framework |
| Open academic datasets | Grand Challenge, NIH TCIA | Too small, not current, not commercially licensed for AI product submissions |

**Moat:** (1) Supply-side lock-in via long-term provider agreements (years to replicate), (2) regulatory expertise in FDA/CE-grade data curation, (3) data flywheel -- each additional study increases dataset diversity and value.

---

## 7. Go-to-Market Strategy

Enterprise B2B direct sales targeting: (1) life sciences R&D teams using imaging biomarkers in clinical trials, (2) medical device AI companies with active FDA/CE submissions, (3) health systems building in-house AI capabilities.

Initial buyers are companies with a documented FDA regulatory AI submission in progress -- time-sensitive and budget-committed. The Advocate Health strategic investment provides a channel to health-system-adjacent buyers. Geographic expansion (EU, GDPR-compliant datasets for CE Mark) is a material growth lever, as non-US imaging data provides demographic diversity that US-only datasets lack.

---

## 8. Team

**Martin Willemink (Co-Founder and CEO):** Has navigated complex healthcare data partnership structures with institutional providers and enterprise customers. Alchemist Accelerator plus YC double-track with progression to a healthcare-specialist VC-led Series A demonstrates execution capability in a difficult domain.

**Jie Wu (Co-Founder):** Technical co-founder with data engineering background.

**Assessment:** The team has executed in a notoriously difficult market -- closing provider data agreements, achieving regulatory-grade curation standards, and building enterprise customer relationships. The Advocate Health Series A co-investment is the clearest external validation of domain credibility. A 32-person team signals disciplined hiring with operational capacity for enterprise growth.

---

## 9. Financials & Funding

- **Total Raised:** ~$15.6M ($5.2M Seed, Jan 2023; $10.4M Series A, Sep 2024)
- **Lead Investors:** iGan Partners (Series A lead), Advocate Health (strategic co-investor), YC, Alchemist Accelerator
- **Team Size:** 32 -- capital-efficient for a Series A
- **Revenue:** Not publicly disclosed; enterprise healthcare data SaaS typically achieves $500K-$2M ARR by Series A; the Advocate Health bilateral relationship (data supplier + investor) is a structurally powerful arrangement that de-risks both supply continuity and enterprise revenue

---

## 10. Risks & Mitigations

| Risk | Severity | Mitigation |
|---|---|---|
| HIPAA breach or de-identification failure | High | SOC 2 compliance; Advocate Health institutional governance credibility |
| Large health systems building internal data platforms | Medium | Consortium aggregation is more efficient; cross-institutional diversity is the product |
| Synthetic data maturation reducing demand for real imaging data | Medium-Long | Synthetic imaging requires real data to train generative models; Segmed may be a required upstream input |
| IQVIA or Veeva expanding into imaging data | Medium | First-mover provider network advantage; regulatory expertise gap for incumbents |
| Long enterprise sales cycles | Medium | Series A runway; dedicated enterprise sales team required |
| Limited public founder track record | Low | Series A institutional investors imply deep diligence; Advocate Health involvement de-risks domain credibility |

---

## 11. Investment Thesis

**Bull Case:** Segmed is building the toll booth on the healthcare AI regulatory road. As pharma companies increasingly use imaging biomarkers in oncology and neurology trials, longitudinal imaging datasets become mission-critical infrastructure with high switching costs. The Advocate Health strategic co-investment could unlock a large-scale supply agreement spanning one of the largest US hospital networks.

**Core Thesis:** Segmed is the AWS S3 for healthcare imaging data -- a regulated, hard-to-replicate utility layer that becomes more valuable as the healthcare AI stack above it matures. The $10.4M Series A at a 32-person company suggests a revenue inflection point.

**Recommendation: Watchlist with active monitoring.** The risk-adjusted thesis is compelling for a healthcare-focused fund with a 7-10 year horizon. Key milestones: (1) ARR or enterprise case study disclosure, (2) Advocate Health data contribution scope, (3) additional FDA-cleared AI products built on Segmed datasets, (4) provider network expansion to non-US geographies.

---

## 10 Founder Questions

1. What is current ARR and the growth rate in the 12 months following the Series A close? What is the revenue split between subscription and dataset licensing?

2. What is the nature of Advocate Health's involvement -- data supply partner, paying customer, or both? What are the scope and exclusivity terms of the data sharing agreement?

3. How many healthcare provider partners are currently active in the network? What is the typical data contribution agreement structure in terms of exclusivity, revenue share, and term length?

4. How many FDA 510(k) or De Novo clearances have been obtained by customers using Segmed data as part of the regulatory package? Can any be publicly named?

5. As synthetic medical imaging data matures via diffusion models, how does the team view long-term demand for real-world imaging data? Is synthetic data generation being evaluated as a product extension?

6. What is the typical enterprise sales cycle length and ACV? Who is the primary economic buyer -- AI research teams, regulatory affairs, or clinical operations?

7. Which geographies are currently represented in the provider network, and are there regulatory barriers to serving EU customers with EU-sourced vs. US-sourced data?

8. What is Segmed's defense if IQVIA or Veeva decides to compete directly in imaging data? Do any provider contracts include exclusivity provisions?

9. What are the top three roles being filled with Series A capital, and is there a dedicated regulatory affairs expert in-house?

10. What is the current burn rate and runway? Is the target outcome a standalone path to profitability, or strategic acquisition by a large health data company such as IQVIA, Veeva, or Epic?
