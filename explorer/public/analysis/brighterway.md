# Brighterway — VC Analyst Investment Memo

**YC Batch:** S24 | **Location:** San Francisco, CA | **Category:** AI / Health Tech / LegalTech / Insurance
**Team:** 14 | **Founded:** Unknown (est. 2023–2024) | **Website:** https://www.brighterway.ai
**Data Confidence:** Low — very limited public data; company website returned minimal content; no social profiles, no Crunchbase entry, no press coverage in available sources. Assessment relies almost entirely on YC company description and founder bios.

---

## 1. Executive Summary

Brighterway is an AI-powered medical record review platform targeting the Workers’ Compensation insurance industry. The core product structures and deduplicates disorganized medical records (PDF-heavy), extracts information relevant to a specific claim and physician’s specialty, and presents the relevant subset to physicians and claims handlers — compressing what is often a multi-hour document review task into a fraction of the time. The company is in the S24 YC batch with 14 employees and two Yale-educated co-founders. No current public customer or revenue data is available. The market is a genuine pain point — medical record review in workers’ comp is labor-intensive, expensive, and ripe for automation — and the vertical is underserved by AI tooling compared to clinical or general legal applications. The core risks are limited data depth and the challenge of navigating healthcare data governance and enterprise insurance sales cycles as a young team.

---

## 2. Problem

Workers’ Compensation claims are document-intensive by nature. A single claim can involve thousands of pages of medical records — treatment notes, imaging reports, lab results, referrals, billing records — spanning multiple providers and years of care. Physicians conducting independent medical examinations (IMEs) and claims handlers must review these records to assess causation, treatment appropriateness, disability status, and claim validity. This review is currently manual, slow, and expensive:

- Physicians and claims professionals spend 4–8+ hours per complex claim reviewing records
- Medical records arrive as unstructured PDFs with inconsistent formatting, duplicates, and poor organization
- The relevant information for a given specialty or injury type is a small fraction of the total document set
- Errors and missed information have material financial and medical-legal consequences

The US WC market processes approximately 2.8 million claims annually with an average total claim cost exceeding $40,000. Medical costs represent roughly 60% of WC claim costs. Reducing review time and improving accuracy has direct financial value to insurers, TPAs, and medical reviewers.

---

## 3. Solution / Product

Brighterway’s platform performs three core functions:

1. **Structuring and deduplication:** Takes disorganized multi-PDF medical record sets and organizes them into a coherent, deduplicated structure — eliminating redundant records that inflate review burden
2. **Relevance extraction:** Identifies and surfaces the content most relevant to the treating physician’s specialty and the specific injury or claim at hand
3. **Claims Intelligence:** Presents a structured, filterable view of claim facts, timelines, risks, and context (per the website tagline: “Claims Intelligence Platform”)

The net effect: physicians and claims handlers begin from an already-organized, specialty-filtered subset of records rather than raw PDFs — dramatically compressing review time. No pricing, integration details, or product screenshots are publicly available.

---

## 4. Market Size and Opportunity

Workers’ compensation is a large, well-defined, and relatively underdigitized insurance vertical:
- US WC market premiums: ~$55B annually (NCCI data)
- Medical record review spend: independent medical review (IMR) and utilization review (UR) estimated at $2–$4B annually in the US
- Addressable buyers: insurance carriers (Liberty Mutual, Zurich, Travelers), TPAs (Sedgwick, Gallagher Bassett, ESIS), independent medical review organizations (IMOs), and WC litigation law firms

Adjacent expansion: general liability, auto insurance claims, long-term disability (LTD), and broader personal injury legal markets all involve similar medical record review workflows. Total addressable market across adjacent verticals could reach $10B+. WC is a smart beachhead: specific enough to build domain expertise, large enough to sustain a venture-scale business.

---

## 5. Business Model

Pricing not publicly disclosed. Based on the market and product, the likely model is enterprise SaaS with either per-claim pricing (a fee per claim processed, common in insurance workflow tools), seat-based SaaS (monthly fees per reviewer or claims handler), or volume-tiered pricing based on record pages processed per month. Enterprise insurance buyers typically require multi-year contracts, compliance documentation (SOC 2, HIPAA where PHI is involved), and procurement cycles of 3–9 months. The 14-person team size suggests seed or early Series A capital has been deployed and the company is likely in early commercial revenue or late pilot stage.

---

## 6. Traction and Metrics

No publicly available traction metrics. Indicators from available data:
- **14-person team** at S24 batch — meaningful progress and likely seed capital deployed
- **3 active job postings** — modest hiring suggests commercial activity without aggressive scale-up
- **No Crunchbase, LinkedIn, or Twitter presence** — either deliberate stealth posture or very early public presence; not necessarily concerning in B2B insurance markets where customer references are confidential

The S24 YC batch provides concept validation, but commercial proof points must be gathered through direct diligence. Absence of public metrics is common for early-stage enterprise companies in regulated industries.

---

## 7. Team

**Walker Wells — Co-Founder:** Studied Statistics and Data Science at Yale University. Led a team of interns on a data science project for user engagement tracking at a startup. Solo backpacked for 5 months at age 18 (cited as a signal of independence and initiative). No prior startup founding experience disclosed.

**Jason Apostol — Co-Founder:** Studied Computer Science at Yale University. No prior employment or startup history disclosed beyond academic background.

Assessment: Two Yale graduates (data scientist + computer scientist) is a credible technical founding pair for an AI document-intelligence product. The concern is limited domain expertise in workers’ comp, healthcare administration, or insurance prior to founding. Success will depend significantly on how rapidly the team has built relationships with WC insurers, IMOs, and claims handlers who can validate the product. No named domain expert (ex-insurance executive, WC claims professional) is visible on the founding team, which is a gap to probe.

---

## 8. Competition

**Direct:** Outline Medical (AI-powered medical record organization for legal and insurance use cases); Naviant/Verisk Health (established analytics providers with medical record review capabilities); ClaimLogiq (clinical analytics and review automation for health insurers); Enlitic (AI for radiology, adjacent).

**Indirect:** Veritone/Relativity (AI document review for legal, could expand into medical records); AWS Comprehend Medical/Google Cloud Healthcare API (infrastructure layers); LegalTech players like Harvey AI or Luminance (moving into insurance-adjacent documents).

Differentiation claimed: WC-specific relevance extraction tuned by specialty and claim type, deduplication capability (often missed by general document AI), and the “Claims Intelligence Platform” positioning that goes beyond raw summarization to structured decision support. Depth of WC-specific training data will be the key long-term differentiator.

---

## 9. Technology and Moat

Technical core is document AI (OCR, classification, information extraction, deduplication) applied specifically to medical records in a WC context. Potential moats:

1. **Domain-specific training data:** WC medical record review is narrow enough that a focused dataset creates accuracy advantages that general-purpose document AI cannot easily match
2. **Workflow integration:** Once embedded in a carrier’s or TPA’s claims workflow, switching costs are high
3. **Regulatory knowledge encoding:** Understanding of WC-specific medical-legal frameworks (causation standards, AMA guides, jurisdictional variations) baked into extraction logic is a meaningful barrier

Risk: foundation model improvements reduce differentiation of fine-tuned vertical models, and larger players with better distribution absorb this use case into broader platforms.

---

## 10. Key Risks

1. **Enterprise sales cycle length:** Carriers and TPAs have slow procurement; a young team may struggle with 6–12 month cycles typical of insurance tech.
2. **Domain expertise gap:** Neither founder has disclosed insurance, workers’ comp, or healthcare administration background — a credibility gap when selling to domain experts.
3. **Data access:** Medical records are highly sensitive; HIPAA compliance, BAA negotiations, and carrier data governance requirements could slow customer acquisition significantly.
4. **Limited public data:** Near-complete absence of publicly available information makes risk assessment difficult and suggests the company may be pre-revenue or in early discovery.
5. **Competitive encroachment:** Established insurtech analytics vendors (Verisk, Mitchell International) have existing relationships with every major WC carrier and could replicate or acquire this capability.
6. **Team depth:** 14 people with two recent college graduates leading — strong technical capability but potentially thin enterprise go-to-market experience.

---

## 11. Investment Verdict

**Conditional Interest — Strong Concept, Insufficient Data for Conviction.** The problem is real, the market is well-defined, and the WC beachhead is a smart, specific focus in an underserved space. The two Yale founders have the technical credentials to build the product. However, the near-complete absence of public traction data, the lack of disclosed industry domain expertise on the founding team, and the very limited public presence create significant uncertainty. Before any investment decision, direct diligence must establish: (a) current revenue or paid pilots, (b) customer names and feedback from insurance buyers, (c) how the team built initial WC domain knowledge, and (d) whether there is a clinical or insurance advisor with actual industry access. If those conversations reveal paying customers and a credible GTM approach, the seed-to-Series-A bridge could be interesting.

---

## 10 Questions for the Founders

1. Who are your first paying customers or active pilots, and how did you acquire them?
2. How did you develop expertise in the workers’ compensation claims process — do you have an industry advisor, domain co-founder, or strategic partner?
3. What specific data sources and annotation processes did you use to train the medical record extraction model for WC-specific relevance?
4. How do you handle HIPAA compliance and the chain of custody for highly sensitive medical records through your platform?
5. What are the primary objections you hear from WC carriers and TPAs in the sales process, and how do you overcome them?
6. How does your platform handle jurisdictional variation in workers’ comp standards across 50 states (different AMA guides editions, causation standards)?
7. What is the average time savings per claim your customers have measured after adopting Brighterway vs. their previous review process?
8. Are you currently integrated into any existing WC claims management systems (Guidewire, Duck Creek, Majesco), and what does that integration look like?
9. What is your current headcount split between technical and go-to-market functions, and how are you thinking about expanding the sales team?
10. What does the ideal Series A profile look like — what milestones will you have hit in the next 12 months, and what metrics will anchor the round?
