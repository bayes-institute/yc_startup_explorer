# Sieve -- Investment Memo

**Batch:** W22 | **Stage:** Series A/Growth | **Location:** San Francisco, CA | **Team Size:** 18

---

## 1. Executive Summary

Sieve is the only AI research lab exclusively focused on video data for frontier AI, operating
at the intersection of the two most capital-intensive trends in technology: the AI training
data market and the video modeling revolution. The company builds exabyte-scale video
infrastructure, applies novel video understanding techniques, and delivers high-quality
training datasets -- including video, audio, image, and interaction data -- to frontier AI
labs, Fortune 100 companies, and fast-growing generative AI startups. With 18 employees
(the largest team of the five companies reviewed), a W22 vintage, an ~$4M seed raise, and
customers who trust them with critical training data decisions, Sieve is the most mature
company in this set. The primary questions are valuation, competition from Shofo (W26) and
others, and whether the market will consolidate around one or two dominant data providers.

---

## 2. Company Overview

| Field | Detail |
|---|---|
| Company | Sieve |
| Founded | 2022 |
| Website | https://sievedata.com |
| YC Batch | W22 (Winter 2022) |
| Tagline | Video datasets for frontier AI |
| Industry | Developer Tools / Video / Data Labeling / Data Engineering / AI |
| Group Partner | Diana Hu |
| Seed Raise | ~$4M (announced November 2022) |
| Job Postings | 8 open roles |

Sieve describes itself as "the multimodal data lab" -- a positioning evolution from pure video
to a broader mandate covering video, audio, image, and interaction data. This expansion
reflects the convergence of modalities in frontier model training and positions Sieve at the
center of multimodal AI's infrastructure needs.

---

## 3. Problem & Market Opportunity

**The Problem:** Frontier AI labs face a severe and growing shortage of high-quality,
domain-specific multimodal training data. The challenges are:

1. **Scale:** Training frontier video models requires petabytes of video with precise
   annotations -- far beyond what any lab can collect and curate independently.
2. **Quality:** Raw internet video is noisy, rights-encumbered, and lacking the metadata
   needed for targeted training.
3. **Specificity:** Labs need specific distributions: coherent scenes, editing pairs
   (before/after), synchronized audio-visual data, interaction traces, computer-use sequences.
4. **Speed:** Research iteration cycles require data delivery in days, not months.
5. **Compliance:** IP rights, consent, and data licensing are actively litigated.

**The Market:**
- Video constitutes ~80% of global internet traffic, and video modeling is the next frontier
  after language modeling.
- The AI training data market is projected to reach $10B+ by 2028, with video/multimodal
  data as the fastest-growing segment.
- Customers include: frontier AI labs, Fortune 100 companies deploying video AI (media,
  retail, manufacturing, automotive), and generative AI startups.
- Video generation (Sora, Runway, Kling, Pika) is attracting billions in investment, and
  each is a potential data customer.
- Robotics companies represent a rapidly growing buyer segment.

**TAM:** The addressable market for high-quality multimodal training data is plausibly
$5-20B over five years.

---

## 4. Solution & Product

Sieve operates a full-stack multimodal data pipeline:

**1. Source**
Captures and aggregates multimodal data across real-world, digital, and simulated environments
-- including proprietary collection, partnerships with content rights holders, and simulation
pipelines.

**2. Filter**
Scores ingested data for semantics, rights clearance, artifacts, compression quality, and
task-specific quality signals. This filtering layer is where Sieve's video understanding AI
adds value that raw data brokers cannot replicate.

**3. Index**
Maintains a searchable index of billions of videos, images, audio clips, and interaction
traces using purpose-built detectors and embeddings -- enabling precise retrieval for narrow
data specifications.

**4. Annotate**
Adds dense labels: captions, transcripts, object labels, action metadata, camera signals,
UI events, and custom annotation schemas. Human QA is integrated for quality assurance.

**5. Deliver**
Packages training-ready datasets, evaluation sets, and environments for secure delivery --
including SOC 2 Type 2 controls, end-to-end encryption, and custom data retention policies.

**Data types offered:** High-quality video (coherent scenes, clean motion, physics), editing
pairs (before/after media for controlled generation), audio-visual data (synchronized video,
speech, music, sound), computer-use interaction data, and simulated environments.

---

## 5. Business Model

Sieve operates on a bespoke enterprise data contract model:

| Component | Description |
|---|---|
| Custom dataset delivery | Negotiated contracts based on data volume, complexity, and SLA |
| Pre-packaged datasets | Ready-to-use catalog datasets for standard research needs |
| Data environment delivery | Custom simulation environments and evaluation sets |
| Ongoing data partnerships | Recurring relationships with labs needing continuous data refresh |

This is a high-ACV, relationship-driven business -- contracts with frontier AI labs likely
range from $500K to $10M+ per engagement. The "purchase agreement based on data volume,
task complexity, and annotations" language confirms negotiated enterprise pricing.

---

## 6. Competitive Landscape

| Competitor | Approach | Weakness vs. Sieve |
|---|---|---|
| Scale AI | Full-service labeling, broad modalities | Less specialized video infrastructure; not video-native |
| Shofo (YC W26) | Searchable video library with agentic delivery | Earlier stage; less proven at frontier lab quality bar |
| Appen / Lionbridge | Human annotation bureaus | No proprietary video infrastructure; slow; expensive |
| Coactive.ai | Video understanding platform | Developer tooling focus vs. data delivery |
| In-house lab data teams | Custom scraping and annotation | Resource-intensive; labs prefer to outsource |

Sieve's primary competitive moat is: (1) exabyte-scale proprietary video infrastructure
built over three years, (2) purpose-built video understanding models for filtering and
annotation, (3) established trust relationships with frontier AI labs, and (4) SOC 2 Type 2
compliance enabling data delivery to security-conscious enterprise buyers.

---

## 7. Traction & Milestones

- YC W22 batch -- three years of development ahead of W26 peers
- ~$4M seed raise announced November 2022
- 18 employees -- the largest and most mature team among the five companies reviewed
- 8 active job postings -- aggressive scaling posture
- Trust from "frontier AI labs, Fortune 100 companies, and fast-growing generative AI startups"
- SOC 2 Type 2 compliance -- indicates enterprise sales maturity and security posture
- "Hundreds of petabytes of curated multimodal data" -- meaningful scale claim
- Expanded from video-only to full multimodal (video, audio, image, interaction data)

---

## 8. Team

| Name | Role | Background |
|---|---|---|
| Mokshith Voodarla | CEO & Co-Founder | Computer vision at Scale AI, NVIDIA, and Ford; UC Berkeley EECS; met co-founder on high school robotics team |
| Abhinav Ayalur | CTO & Co-Founder | Computer vision, data analysis, API development at Second Spectrum, NVIDIA, Microsoft, Niantic; UC Berkeley EECS |

**Assessment:** This is an exceptionally well-matched founding team for this problem. Both
founders have direct experience at the intersection of computer vision, data infrastructure,
and AI systems -- at companies (Scale AI, NVIDIA, Ford, Microsoft, Niantic) that represent
the exact customer profile Sieve serves. The Scale AI experience (Voodarla) is particularly
relevant: Scale is the leading data labeling company, and having a founder who worked there
and understood its limitations from the inside is a meaningful origin story. The decade-long
friendship (high school robotics team) suggests co-founder durability. Both hold UC Berkeley
EECS degrees, adding further technical credibility.

---

## 9. Financials & Use of Funds

- Seed round: ~$4M (November 2022)
- Current round status: Not publicly disclosed; with 18-person team and 8 open roles, a
  Series A is likely either in progress or recently closed

**Use of funds (current stage):**
- Infrastructure: Petabyte-scale video storage and processing (GPU compute for video
  understanding, cloud storage at exabyte scale)
- Research: Novel video understanding models for filtering, indexing, and annotation
- Enterprise sales and customer success
- Team expansion (8 open roles)

**Capital intensity note:** Sieve's model is fundamentally infrastructure-intensive. The
business only makes economic sense if (1) contract ACV is very high (which the frontier
lab customer profile supports) and (2) the data and models appreciate in value over time.

---

## 10. Risks & Mitigations

| Risk | Severity | Mitigation |
|---|---|---|
| Frontier AI labs building in-house data infrastructure | High | Speed, scale, and specialization advantage; labs' core competency is model research |
| Data rights and copyright litigation (NYT vs. OpenAI precedent) | High | SOC 2 compliance and rights-filtering layer; must build legal framework for each data type |
| New entrants (Shofo, Scale AI video division) eroding pricing | Medium-High | Three-year infrastructure head start; established customer relationships; high quality bar |
| Compute and storage cost inflation | Medium | Infrastructure costs trended down; proprietary data compounds in value relative to compute |
| Customer concentration (few large frontier lab contracts) | Medium | Fortune 100 and startup diversification reduces single-customer risk |
| Synthetic video data reducing need for real-world data | Medium | Generated and real data are complementary; Sieve can offer both; editing pairs are a use case |
| Regulatory changes around AI training data provenance | Medium | SOC 2 and rights infrastructure positions Sieve ahead of potential regulations |

---

## 11. Investment Recommendation

**Rating: High Conviction -- Lead or Participate in Series A**

Sieve is the most mature and de-risked company in this review set. Three years of
infrastructure development, an established frontier lab customer base, SOC 2 compliance,
and a founding team with direct domain expertise at Scale AI and NVIDIA make this a high-
confidence investment. The multimodal data market is entering its highest-growth phase as
video generation, robotics, and embodied AI converge on a common data problem that Sieve
is uniquely positioned to solve.

The key diligence question is valuation relative to ARR -- a company with 18 employees and
8 open roles in 2026 is likely approaching or past the Series A stage. Understanding the
current round terms and revenue trajectory is the critical input for investment decision.

**Recommended next steps:** Request financial package (ARR, growth rate, gross margin,
customer count and concentration); validate infrastructure scale claim; speak with two
frontier AI lab customers; evaluate Series A terms relative to comparable data infrastructure
companies (Scale AI, Labelbox, Coactive).

---

## 10 Questions for the Founders

1. What is your current ARR, monthly revenue run rate, and year-over-year growth? How many
   active enterprise customers do you have, and what is revenue concentration in your top
   three accounts?

2. "Hundreds of petabytes of curated multimodal data" is a significant claim. What is the
   breakdown by modality, and how do you define "curated" -- what percentage has been
   filtered, annotated, and rights-cleared?

3. The data rights landscape for AI training data is actively litigated. How do you handle
   copyright, consent, and licensing for video sourced from the internet, and what is your
   exposure if source licensing terms change retroactively?

4. Frontier AI labs are your most valuable customers. What is preventing them from building
   this infrastructure internally, and at what scale does insourcing become economically
   rational for them?

5. You've expanded from video to full multimodal (audio, image, interaction traces). How
   did this expansion happen -- customer pull or product push -- and what is the revenue
   split across modalities today?

6. Synthetic video generation (Sora, Runway, Kling) is advancing rapidly. How do you see
   synthetic data affecting demand for real-world curated video data over the next three
   years -- threat, complement, or new business line?

7. SOC 2 Type 2 is a meaningful compliance achievement. What additional certifications
   (GDPR, HIPAA, FedRAMP) are customers requesting, and how do international data
   regulations affect your sourcing strategy?

8. With 18 employees and 8 open roles, you're in active scaling mode. What is the headcount
   plan for the next 12 months, and what is the single biggest organizational constraint
   on growth today?

9. Shofo (YC W26) is positioning as "the world's largest video library" with an agentic
   search model -- directly competitive positioning. How do you expect the video training
   data market to consolidate, and what is your strategy to maintain pricing power as
   competition increases?

10. What is the long-term endgame for Sieve -- independent public company, acquisition by
    a major AI lab or cloud provider, or a different outcome? And what is the current
    fundraising situation -- are you raising a Series A, and if so, at what terms?
