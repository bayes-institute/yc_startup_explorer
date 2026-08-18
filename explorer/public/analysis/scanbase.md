# Investment Memo: Scanbase

**Date:** August 2026  
**Batch:** YC W23  
**Stage:** Seed  
**Sector:** Computer Vision, Health Tech, Telemedicine, AI, Machine Learning  
**Location:** Los Angeles, CA  
**YC Partner:** Tom Blomfield

---

## 1. Executive Summary

Scanbase provides a simple API that converts photos of rapid diagnostic tests (COVID-19, flu, RSV, STDs, and others) into structured digital results. Medical companies integrate the API to add automated test result reading to their at-home testing apps, removing the need for users to self-interpret test lines. The product sits at the intersection of computer vision, digital health, and the massive at-home diagnostics market that exploded during COVID and has since matured into a durable multi-billion-dollar category. With a 10-person team backed by YC (W23) and endorsed by Tom Blomfield (founder of Monzo), Scanbase has a clear wedge product and a real distribution opportunity through OEM test manufacturers. The central question is whether Scanbase can expand beyond its initial COVID/flu diagnostic wedge into a broader diagnostics platform before the at-home testing market commoditizes.

**Recommendation: Conditional Interest -- attractive wedge product; need to understand revenue metrics and expansion roadmap.**

---

## 2. Company Overview

| Field | Detail |
|---|---|
| Founded | 2022 |
| YC Batch | Winter 2023 |
| Headcount | 10 |
| HQ | Los Angeles, CA |
| Website | scanbase.com |
| YC Partner | Tom Blomfield (founder of Monzo) |

---

## 3. Problem and Market Opportunity

**The Problem:** Rapid diagnostic tests (lateral flow assays) are simple, affordable, and ubiquitous -- but reading results requires human interpretation of faint lines that can be ambiguous. Self-interpretation leads to errors: false negatives when users miss faint positive lines, false positives from evaporation lines, and inconsistent reporting to healthcare providers. Medical companies that sell at-home tests (manufacturers, telemedicine platforms, employer health programs) want to provide a digital result -- but building computer vision infrastructure from scratch is expensive, time-consuming, and requires FDA regulatory expertise.

**The Market:** The global rapid diagnostic test market was ~$30B in 2023, with at-home testing representing a rapidly growing segment driven by COVID adoption (global at-home COVID test market peaked at ~$12B in 2022 and has normalized to ~$4-5B). Beyond COVID, the at-home testing market is expanding into flu, RSV, HIV, STDs, strep, UTIs, and fertility -- each a multi-billion-dollar diagnostic category. The total addressable market for digital diagnostics infrastructure (the layer Scanbase occupies) is reasonably estimated at $500M-$2B annually across all test types.

**Regulatory tailwind:** FDA Emergency Use Authorization pathways for software-aided diagnostic reading have been established during COVID. The FDA digital health center has issued guidance on AI/ML-based diagnostic software that provides a navigable (if complex) pathway.

---

## 4. Product and Technology

Scanbase core product is a REST API:

**Input:** A photo of a rapid diagnostic test (taken by a phone camera).
**Output:** A structured result (positive/negative/invalid), confidence score, next steps, and treatment recommendations.

**Technical components:**
- Computer vision model: detects test cartridge, identifies control and test lines, reads line intensity and pattern
- Test type recognition: identifies the specific test being analyzed (manufacturer, disease)
- Result interpretation: maps image analysis to clinical result categories
- Clinical intelligence layer: provides next steps and treatment pathways based on result

**Integration simplicity:** API-first design allows medical companies to integrate with a few lines of code. No proprietary hardware required -- standard smartphone camera is sufficient.

**Supported test types:** COVID-19, flu (A and B), RSV, STDs (implied by tagline). Expansion to additional test types is a straightforward training data and validation effort.

**FDA pathway:** This is the critical open question. Software that aids in diagnostic interpretation is regulated as a Software as a Medical Device (SaMD) under FDA guidance. The level of regulatory oversight depends on whether the software is "de novo" or classified as Class II/III. Scanbase must have clarity on their regulatory strategy.

---

## 5. Business Model and Monetization

API-based usage model (inferred):

- **Per-scan pricing:** Charge per API call (per test analyzed). At $0.10-$1.00 per scan, a medical company processing 100,000 tests/month generates $10,000-$100,000 MRR per customer.
- **Platform/integration fees:** Annual platform access fee for enterprise customers wanting SLAs, custom models, and support.
- **White-label:** Custom-branded result experiences for test manufacturers embedding Scanbase in their apps.

The API model is inherently scalable -- as at-home testing volume grows, Scanbase revenue grows proportionally without proportional headcount increase.

---

## 6. Traction and Customers

Scanbase was featured as a TechCrunch "favorite" from YC W23 Demo Day (April 2023) and covered in the Crunchbase article noting the W23 batch shift toward AI, DevTools, and B2B. The company describes itself as a "seed stage diagnostic scanning API used by at-home test manufacturers."

**Positive signals:**
- "Used by at-home test manufacturers" -- implies B2B OEM relationships, not consumer direct
- Team of 10 suggests meaningful operations for a seed-stage company
- No zero-open job postings (no current postings) could indicate either team is complete or hiring is paused

**Gap:** No disclosed revenue, customer count, or scan volume. The at-home COVID testing market has contracted significantly from 2022 peaks, which raises the question of whether Scanbase revenue has been impacted and whether expansion to non-COVID diagnostics is generating replacement growth.

---

## 7. Team

| Name | Role | Background |
|---|---|---|
| Jeffrey Lange | Co-Founder and CEO | Graduate of Rhode Island School of Design (RISD); seed stage diagnostic scanning API background |
| Steve Roger | Co-Founder and CTO | CS degree, UC Berkeley; 10+ years building enterprise-level APIs and products; ex-LinkedIn |

This is an unusual founding team composition: a designer (RISD) partnered with a senior engineer (UC Berkeley CS, LinkedIn). The CEO background in design rather than medicine or engineering raises questions about domain expertise in healthcare regulation -- but design-first thinking can be a genuine differentiator in a market where medical apps are notoriously poor UX. Steve Roger enterprise API experience from LinkedIn is directly relevant to building a scalable, reliable API business.

**Concern:** Neither founder has disclosed medical, regulatory, or clinical background. For a product that assists in medical diagnosis, FDA regulatory expertise is essential. The team should have a clinical advisor or regulatory lead, or should articulate a clear strategy for navigating SaMD classification.

---

## 8. Competition and Differentiation

| Competitor | Positioning | Scanbase Edge |
|---|---|---|
| Ellume / Cue Health | Proprietary hardware-based digital readers | Scanbase is software-only / hardware-agnostic |
| Buoy Health / K Health | Symptom checker and telemedicine | Different layer; Scanbase is diagnostic imaging API |
| Scanwell Health | Mobile app for lateral flow test reading | Direct competitor; acquired by LabCorp in 2021 |
| myLAB Box | At-home STD testing with results reporting | Potential customer / integrator rather than competitor |
| In-house computer vision (test manufacturers building own) | Large manufacturers building own image analysis | Scanbase speed-to-market; multi-test breadth; ongoing model improvements |

**Key insight:** The Scanwell Health acquisition by LabCorp in 2021 for digital lateral flow test reading is a validation event for Scanbase model -- and suggests a potential acquisition path if Scanbase builds sufficient scale.

---

## 9. Risks and Mitigants

| Risk | Severity | Mitigant |
|---|---|---|
| FDA regulatory risk: SaMD classification could require 510(k) or De Novo clearance | High | Early regulatory strategy; engage FDA consultant; start with wellness/non-diagnostic positioning |
| COVID testing market contraction reduces near-term revenue | High | Expansion to flu, RSV, STD, fertility reduces concentration |
| Large test manufacturers build in-house computer vision | Medium | Speed advantage; multi-test breadth; Scanbase improvements compound with scale |
| Diagnostic accuracy liability: false negative or positive result leads to adverse outcome | Medium | Clinical validation; conservative confidence thresholds; clear disclaimers |
| Healthcare IT integration complexity (FHIR, HL7, EHR systems) | Low-Medium | API-first design; enterprise customers handle integration |

---

## 10. Investment Thesis

**Bull case:** Scanbase sits at the API infrastructure layer of a large, growing, and regulated market. At-home diagnostics is a multi-billion-dollar industry with structural tailwinds (telehealth adoption, consumer health awareness, employer wellness programs). Scanbase API-first model allows rapid scaling without proportional headcount growth. If the company can (a) establish FDA clearance for its core test types, (b) expand to 8-10 test categories, and (c) sign 5-10 major at-home test manufacturers as anchor customers, it becomes mission-critical infrastructure for digital diagnostics. The Scanwell/LabCorp acquisition precedent suggests M&A optionality.

**Bear case:** The COVID testing market that powered initial demand has contracted sharply. Without a clear FDA pathway, Scanbase cannot be embedded in legally marketed medical diagnostic products -- limiting it to wellness positioning. The founding team lacks clinical and regulatory domain expertise, and the market is characterized by healthcare-specific sales cycles (long, relationship-driven) that are capital-intensive to navigate.

---

## 11. Recommendation

**Status:** Conditional Interest  
**Next Step:** Understand revenue trends (COVID decline vs. expansion growth), FDA regulatory strategy, and current customer pipeline. Identify whether any anchor test manufacturer has signed a multi-year contract.  
**Valuation Sensitivity:** Reasonable seed entry at $8M-$15M post-money; requires clarity on FDA pathway and evidence of non-COVID revenue growth before conviction.

---

## 10 Questions for the Founders

1. What is your current MRR and total scan volume, and how have both trended as the COVID testing market has normalized?
2. How many at-home test manufacturers have integrated the Scanbase API? What does a typical integration look like -- are these revenue-generating contracts or pilots?
3. What is your FDA regulatory strategy? Are you pursuing De Novo clearance, 510(k), or positioning as a "wellness" tool outside FDA jurisdiction? Have you engaged an FDA consultant?
4. What test types beyond COVID/flu/RSV/STD are you planning to support, and what is the timeline and technical effort to add a new test type?
5. Scanwell Health was acquired by LabCorp in 2021 for building essentially the same product. Are you in conversations with diagnostics companies or labs about strategic interest in Scanbase?
6. Your CEO background is in design (RISD) rather than medicine or engineering. How does that shape the product -- and who on the team or advisory board has the clinical and regulatory expertise to navigate FDA?
7. What is the pricing model -- per-scan API fees, annual platform access, or white-label licensing? What is your average revenue per customer per month?
8. The at-home testing market is expanding beyond infectious disease into fertility, mental health biomarkers, and chronic disease monitoring. Which of these adjacencies is Scanbase investing in, and what is the timeline?
9. What is your current burn rate and runway, and what does the next funding round need to accomplish?
10. Your API reads photos taken by smartphone cameras in uncontrolled lighting conditions. What is your accuracy rate across test types, and how does performance degrade in poor lighting or with low-quality camera hardware?