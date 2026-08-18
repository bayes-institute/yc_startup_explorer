# Investment Memo: Delineate

**Batch:** W25 | **Status:** Active | **Location:** Boston, MA | **Team Size:** 20
**Website:** https://delineate.pro/ | **YC Profile:** https://www.ycombinator.com/companies/delineate
**YC Group Partner:** Jared Friedman

---

## 1. Executive Summary

Delineate is building AI agents that accelerate clinical trial design for pharmaceutical companies by converting the vast, fragmented landscape of existing clinical trial literature into structured, queryable datasets. The company's core insight is that drug developers spend months manually synthesizing research evidence when designing new trials -- a process Delineate compresses from months to days. With a 0B addressable market where saving even one day of development time generates -5M in revenue potential, the value proposition is immediately legible to enterprise buyers. Already working with two of the largest pharmaceutical companies -- including one building the largest dataset on a drug class ever constructed -- Delineate has demonstrated enterprise validation fast out of YC W25. The 20-person team is notably large for a company at this stage, reflecting rapid hiring after achieving early customer conviction.

---

## 2. Company Overview

Delineate ingests and processes the body of clinical trial research -- publications, ClinicalTrials.gov data, regulatory submissions, and internal trial reports -- and transforms it into curated, specialized datasets that drug developers use to design better trials faster. Their AI agents handle the work that currently requires teams of scientists to do manually: reading thousands of papers, extracting relevant data points, normalizing terminology, and surfacing the evidence base relevant to a specific research question or trial design decision.

The company positions itself at the intersection of AI, SaaS, and biotech, focused on the drug development design phase -- upstream of clinical execution, where decisions have outsized downstream consequences on trial success rates, timelines, and regulatory outcomes.

---

## 3. Problem

Designing a clinical trial is an evidence synthesis problem at massive scale. Before advancing to a new phase of development, pharmaceutical scientists must review all prior research on the drug class, target indication, patient populations, endpoints, competitor trials, and regulatory precedents. This process is: (1) months of manual effort -- teams of 3-10 scientists spend 3-6 months per trial design decision; (2) high error risk from incompleteness -- missing a relevant trial can lead to flawed trial design and regulatory rejection; (3) enormous cost of delay -- large pharma trials cost 0-500M+ to run, and one day of development delay translates to -5M in foregone revenue for a successful drug; (4) severe information fragmentation -- clinical evidence is spread across PubMed, ClinicalTrials.gov, conference proceedings, internal databases, and proprietary sources in inconsistent formats. No existing tool comprehensively addresses this synthesis problem with the specificity and completeness that trial design decisions require.

---

## 4. Solution

Delineate's platform deploys AI agents to: (1) ingest clinical trial data from all available sources; (2) structure that data into specialized datasets organized by drug class, indication, endpoint, and patient population; (3) surface quantitative evidence answering specific trial design questions (e.g., which endpoints have been used in Phase 2 trials for this mechanism? What were dropout rates? What was control arm performance?); (4) continuously update as new trial data becomes available. The result is that scientists who previously spent months manually building an evidence base can access a structured, comprehensive dataset in days or hours. One flagship use case: helping a customer get to the next phase faster by creating the largest dataset on a specific drug class ever constructed -- operationally impossible through manual research.

---

## 5. Market Opportunity

**Total Addressable Market:** Delineate cites a 0B market, consistent with estimates for clinical trial optimization software and data analytics in drug development. The broader drug development software market is a -12B market growing at 12-15% annually.

**Serviceable Market:** Clinical development, regulatory affairs, and medical affairs teams at pharmaceutical and biotech companies. Global pharma R&D spend exceeds 50B annually, with a meaningful portion allocated to evidence synthesis, competitive intelligence, and trial design consultancy.

**Revenue potential per customer:** If saving one day of clinical development is worth -5M, and Delineate saves weeks to months, the value at stake per customer engagement is 0-100M+. This supports premium enterprise pricing at six figures or more annually per customer.

**Tailwinds:** Regulatory agencies (FDA, EMA) increasingly require comprehensive evidence synthesis in submissions; competitive intensity in biopharma creates premium on speed-to-clinic; rapid maturation of AI capabilities for reading, extracting, and synthesizing scientific text.

---

## 6. Business Model

Delineate operates as a B2B SaaS/data platform targeting large pharmaceutical and biotech companies. Likely revenue structures include: annual SaaS subscriptions for ongoing access to the platform and specific dataset domains; project-based engagements for building novel datasets for specific drug classes or indications; per-indication or per-program pricing tied to the value of the trial design decision. Given that customers are large pharma companies making decisions with 0-500M consequences, contract sizes should be significant -- likely 50K-M+ annually per enterprise customer.

---

## 7. Traction

Key signals: two large pharmaceutical company partnerships (closing even one large pharma pilot requires extensive vendor validation, clinical informatics review, and legal/procurement approval; two indicates early product-market validation at the highest quality tier); 20-person team rapid-hired from founding (2024) through YC W25, suggesting strong capital deployment and founder conviction; specific claim to be building the "largest dataset on a drug class ever constructed" for a customer suggests genuine delivery of novel value. The company does not disclose ARR, but two large pharma enterprise customers at likely 50K-M+ each suggests meaningful early revenue.

---

## 8. Team

**Emily Nieves (Co-Founder):** MIT PhD candidate in Biological Engineering with prior industry experience at both Pfizer and AstraZeneca, specifically applying AI to modeling and simulation for drug development optimization. Precisely domain-matched background: she has seen the clinical trial design evidence synthesis problem from the inside at two of the world's top-10 pharmaceutical companies, understands what data scientists there actually need, and has the credibility to sell into those organizations.

**Jawad Iqbal (Co-Founder & CTO):** Masters-level AI/robotics researcher with 2 publications. Former technical project manager for high-impact digital transformation at Lockheed Martin's Advanced Development (Skunkworks) division. The Skunkworks background suggests comfort with complex, ambiguous, mission-critical technical projects -- culturally analogous to building clinical AI under regulatory scrutiny.

**Assessment:** Highly credible founding team with near-perfect domain-product fit. Emily Nieves' direct experience applying AI at Pfizer and AstraZeneca to the exact problem Delineate solves is unusually strong founder-market fit. The 20-person team reflects early conviction, but burn rate management needs monitoring given enterprise sales cycles ahead.

---

## 9. Competition

**Direct:** Citeline (Pharmaprojects/Trialtrove, long-standing pharma intelligence database, not AI-native), Informa Pharma Intelligence (similar legacy database), Elicit/Consensus (AI for scientific literature synthesis, focused on academic researchers not drug development workflows), Cortellis by Clarivate (competitive intelligence for pharma, not specifically for trial design).

**Differentiation:** Delineate's focus on evidence synthesis specifically for trial design -- rather than molecule discovery or trial execution -- is a distinct product wedge. The claim to be building the "largest dataset on a drug class ever constructed" for a customer suggests a differentiated data strategy. Once Delineate builds proprietary structured clinical datasets for a drug class, switching costs for customers using those datasets become very high.

---

## 10. Risks

1. **Enterprise sales complexity in pharma:** Large pharmaceutical companies have 12-24 month vendor evaluation cycles. Revenue recognition and team scale could be misaligned.
2. **Data access and quality:** Output quality depends entirely on comprehensive, accurate input data. Licensing from Citeline, Clarivate, and handling regulatory submission data are non-trivial.
3. **Regulatory positioning of AI outputs:** If Delineate's datasets are used in regulatory submissions, AI-generated evidence synthesis auditability becomes a critical product requirement.
4. **Team size vs. stage:** 20 people at a company founded in 2024 and in YC W25 is aggressive. Burn rate sustainability requires monitoring.
5. **Defensibility of data moats:** Can Delineate build proprietary dataset advantages that are hard to replicate, or can a well-resourced competitor apply the same approach to the same public data sources?
6. **Pharma in-house AI buildout:** Large pharma companies are investing heavily in internal AI capabilities, creating risk that key customers build equivalent capabilities in-house.

---

## 11. Investment Thesis

**Bull case:** Delineate has identified one of the highest-leverage choke points in drug development and is building AI that compresses it from months to days. The founders have direct insider experience at Pfizer and AstraZeneca, giving them both product intuition and customer credibility. Two large pharma partnerships out of the gate validates that the product solves a real, expensive problem. If Delineate becomes the evidence platform that clinical development teams rely on across trials, it can expand into regulatory submissions, competitive intelligence, and medical affairs while accumulating proprietary structured datasets that become a durable moat.

**Bear case:** The pharma enterprise sales cycle is brutal and capital-intensive. Sixteen hires in a company this young creates significant burn if revenue does not scale quickly. Horizontal AI capabilities could commoditize the core synthesis functionality.

**Verdict:** Strong conviction on problem, market, and founder-market fit. The early enterprise traction with two large pharma companies is the key de-risking signal. Key diligence focus: depth of those customer relationships (paid production contracts or funded pilots?), ARR, burn rate sustainability, and how the product handles AI reliability and auditability in regulated use cases.

---

## 10 Founder Questions

1. **Revenue and contract structure:** What is your current ARR, and what are the contract structures with your two large pharma customers -- paid production contracts, funded R&D agreements, or pilots? What is the path to expansion within each account?

2. **Product reliability and auditability:** How do you ensure and demonstrate the accuracy and completeness of your evidence synthesis? What happens when a scientist identifies an important trial your system missed?

3. **Data sources and licensing:** What are your primary data sources for clinical trial evidence? Have you established data licensing agreements with major providers (Citeline, Clarivate, PubMed)?

4. **Sales cycle:** What has the sales cycle looked like with your two pharma customers from first conversation to signed contract? Who is the economic buyer, and what internal stakeholders have veto power?

5. **Competitive displacement:** When you win a deal, what were scientists using before -- manual literature review, Citeline/Cortellis, or internal data science teams? How do you quantify the time savings?

6. **Build vs. buy risk:** Have any of your conversations with large pharma revealed plans to build similar capabilities in-house?

7. **Burn and runway:** With 20 people hired rapidly out of YC, what is your current monthly burn and runway? What revenue milestone triggers the next fundraise?

8. **Regulatory positioning:** Are your customers using Delineate outputs directly in regulatory submissions (IND, NDA, BLA filings)? If so, how are you addressing FDA/EMA expectations for data provenance and AI system validation?

9. **Expansion strategy:** Are you going deep in one therapeutic area first, or building horizontal capabilities across indications? What evidence do you have that your approach generalizes across drug classes?

10. **Founder insight:** What did you see at Pfizer and AstraZeneca that made you certain this problem needed a purpose-built solution rather than being solved by improved internal data science tooling or existing vendors?
