# 83 Sciences — VC Analyst Investment Memo

**YC Batch:** S26  
**Headquarters:** San Francisco, CA  
**Category:** Hard Tech / Advanced Materials Discovery / AI for Science  
**Team:** 3 founders  
**Founded:** 2026  
**Website:** https://83sciences.ai  
**Data Confidence:** Medium-High — website crawled with good content on the value proposition and priority verticals; company is very early stage (S26 batch)

---

## The Industry Reality and Underlying Pain

Materials science has a data waste problem of extraordinary magnitude. The scientific method requires publishing results — but the scientific publishing system only wants positive results. Journals prioritize novelty and success. A paper demonstrating that a new battery cathode material achieved 450 Wh/kg specific energy gets accepted. A paper demonstrating that twelve attempts at improving that cathode failed, and here are the twelve specific conditions under which they failed, does not get published. The conditions under which materials do not work are scientifically essential — they define the decision boundary between what is viable and what is not — but they are trapped in lab notebooks, graduate student hard drives, and internal databases where they do essentially nothing.

83 Sciences estimates that approximately 90% of experimental data generated in materials science and adjacent fields is never published. The YC launch title says it directly: "Materials discovery from the ~90% of experimental data that never gets published."

The consequence is compounding. First, labs worldwide are re-running experiments that other labs have already run and failed — wasting research funding, time, and researcher careers on experiments where the negative outcome is already known somewhere, just not accessible. Second, the AI models trained to accelerate materials discovery are trained on a systematically biased dataset — the published 10% of results, which over-represents successes and under-represents the failure modes. Models trained on biased data make biased predictions. They are overconfident in regions of chemical space where the training data has few negative examples.

Third, and most importantly for the materials market: the slow pace of materials discovery is a direct bottleneck to multiple critical industrial sectors. Battery energy density improvements are limited by new cathode and electrolyte materials. Semiconductor advancement is limited by new 2D material and interconnect development. Catalysis improvements are limited by new catalyst discovery. Each of these sectors has hundreds of billions of dollars of commercial value that is gated by the pace of materials discovery.

83 Sciences' thesis: collect the 90% of unpublished experimental data from research labs, structure it with AI, and use the resulting comprehensive dataset — including the negative results that define what does not work — to train materials discovery models that are dramatically more accurate and useful than anything trained on published literature alone.

---

## The Scientific Premise

Understanding why this approach is compelling requires understanding what negative experimental data contains that positive experimental data does not.

Consider a materials scientist trying to develop a new lithium-sulfur battery cathode. They try 50 different polymer binder formulations. 47 fail — the cathode degrades too quickly, or the cycle stability is insufficient, or the synthesis is not reproducible. Three succeed to varying degrees.

What gets published: the three successes, with detailed characterization of the best one.

What does not get published: the 47 failures, which contain the following information:
- Which binder functional groups cause rapid degradation (allows future researchers to avoid them)
- Which synthesis conditions produce irreproducible results (prevents future researchers from wasting time on those conditions)
- The interaction between binder chemistry and electrolyte composition that determines stability
- The temperature-dependence of the failure modes
- The correlation between synthesis batch size and material quality

This failure data is the decision boundary. A machine learning model trained only on the 3 successes has no information about any of these boundaries. A model trained on all 50 experiments — including the 47 failures — has the information needed to correctly predict which regions of chemical space are viable and which are not. It can direct future experiments toward the parts of the design space that are most likely to succeed, avoiding the failed regions that the unpublished data reveals.

83 Sciences is building the infrastructure to collect this failure data from labs, structure it, and use it to train materials AI that is trained on the complete picture rather than the curated highlights.

---

## Priority Verticals

The 83sciences.ai website identifies four priority domains:

**Energy Storage:** Battery materials — cathodes, anodes, electrolytes, separators. This is the most commercially urgent domain: EV adoption, grid-scale storage, and portable electronics all require better batteries, and every improvement in energy density, cycle life, or cost requires new materials.

**Critical Minerals and Metals:** Processing and extraction of critical minerals — lithium, cobalt, nickel, rare earths — that underpin clean energy and advanced electronics supply chains. Materials for mineral extraction and processing (membranes, sorbents, catalysts for leaching) benefit from the same discovery acceleration approach.

**Catalysis and Chemicals:** Industrial catalysts that drive chemical manufacturing, petroleum refining, pharmaceutical synthesis, and emerging processes like CO2 reduction. Catalyst discovery is a major materials challenge — small changes in composition and structure produce enormous changes in catalytic activity and selectivity.

**Life Sciences Solid Forms:** Pharmaceutical solid-state chemistry — crystal forms, polymorphs, and formulation materials that determine how drugs dissolve, how they are absorbed, and whether they are stable. This is a domain where experimental data is generated in large quantities by pharma companies and where the unpublished negative data (polymorphs that were tried and failed) has significant commercial value.

---

## Product Mechanics

The 83 Sciences approach, based on the website and YC launch description, involves three integrated components:

**1. Data Capture and Structuring**
Labs partner with 83 Sciences to share their unpublished experimental data. The platform handles "effortless capture and structuring of your data, from voice notes to instrument output" — suggesting a system that can ingest diverse, unstructured lab data: handwritten notes, instrument exports, spreadsheets, lab reports, email chains, and protocol documents.

This is a genuinely hard technical problem. Lab data is extraordinarily heterogeneous: different labs use different instruments, different notation conventions, different units, different taxonomies for describing materials and experimental conditions. Normalizing this data into a common schema requires both robust data engineering and deep domain knowledge about what each type of experiment is measuring and how different labs might describe the same measurement differently.

**2. Agentic Scientific Analysis**
"A structured, queryable agentic-record of every experiment that understands failures and proposes optimized process conditions." The platform does not just store the data — it builds a live, queryable scientific knowledge base from it. The AI agent can interpret experimental records, identify patterns across experiments, understand why certain experiments failed based on the structured failure data, and propose new experimental conditions that are predicted to succeed based on what the combined dataset reveals.

**3. Commercialization Pathway**
"We move you to the outcome: publications, patents, scale-up, and industry-academia partnerships." 83 Sciences is not just a data management tool — it is positioned as a partner that helps labs convert their data into commercial value. A lab's unpublished data might contain insights worth patenting. It might reveal conditions worth scaling up. It might be the basis for an industry partnership where a company wants to license the process. 83 Sciences helps navigate all of these pathways.

---

## Founding Team

**Ian Naccarella:** MIT Fellow (commercializing IP from the MIT ecosystem), Strategy Manager at Sila Nanotechnologies (battery materials unicorn; silicon-dominant anode materials for EVs; valued at $3.3B). BCG consultant. BS and MS in Chemical Engineering from Stanford; MBA from Harvard Business School. He has worked inside a battery materials company, which means he knows exactly what the experimental data workflow looks like, what data gets generated and lost, and what value recovered data could have. The MIT commercialization fellowship gives him specific knowledge of how to turn lab data into patents, licensing deals, and startups.

**Eric Riesel:** PhD in inorganic chemistry from MIT, where he "built machine learning systems to analyze complex materials data in minutes instead of days." Research in quantum materials, generative models, and experimental data analysis. "Including one of the first generative approaches for chemical experimental data." BA in Chemistry from Columbia. He is the scientist-ML engineer at the core of the technical platform — someone who has personally experienced the pain of complex materials data analysis and built tools to accelerate it.

**Yankang Yang:** BCG Principal who led the firm's AI program scaling AI tools to 30,000+ users globally. Harvard CS and EE undergraduate. Past research at the Wyss Institute (robotics) and Roswell Park Cancer Institute (biosignals). He bridges deep CS/AI capability with enterprise implementation experience at consulting scale — exactly what is needed to design AI systems that work in real institutional research environments, not just in controlled lab conditions.

Three founders with complementary roles: the domain expert who knows the commercial landscape (Naccarella, from Sila and MIT), the scientist-ML engineer who can build the platform (Riesel), and the AI implementation expert who can deploy it at enterprise scale (Yang).

---

## The Data Moat: Why This Has Defensibility

The most important strategic question for 83 Sciences is: what prevents a competitor from replicating this once the model proves out?

The answer is the data acquisition relationships. Published literature is freely available to anyone — Scifinder, PubMed, the Materials Project, reaxys — and training on it gives no competitive advantage. But unpublished experimental data locked inside individual research labs is not available on the internet. It requires trust relationships, legal agreements, and integration work with each lab's data systems to access.

Once 83 Sciences has signed data partnership agreements with a critical mass of research labs — particularly the most productive labs in each vertical — those relationships become a durable data moat. The data they have access to cannot be accessed by a competitor without replicating the same relationship-building process from scratch. And each new lab's data enriches the model for all participants, creating an incentive structure that reinforces the partnerships.

This is analogous to the data network effect in insurance (the more claims data you have, the better your actuarial models) or in search (the more query-click data you have, the better your ranking models). In materials AI, the training data quality differential between a model trained on 10% published data and a model trained on 100% of experiments (published and unpublished) is likely to be very large — large enough that, once demonstrated, it becomes a powerful sales tool for attracting the next research lab to partner.

---

## Business Model

**Two-sided data partnership model (inferred):**

**From labs to 83 Sciences:** Labs share unpublished experimental data. In return, they receive: (1) access to the AI platform and the broader dataset of insights from all partner labs, (2) help identifying publication, patent, and commercialization opportunities in their data, and (3) potentially revenue sharing if their data contributes to commercially valuable discoveries.

**From industrial customers to 83 Sciences:** Companies in battery manufacturing, semiconductor materials, specialty chemicals, and pharma pay for access to the AI discovery platform — either as a subscription for ongoing research acceleration or as a project fee for specific discovery programs.

**Possible hybrid:** 83 Sciences could also commercialize discoveries directly — identifying high-value material improvements, filing patents, and licensing them to industrial customers. This is a higher-risk, higher-upside model that Naccarella's MIT commercialization experience directly prepares him for.

---

## What Is Missing from Public Data

- The specific data partnership agreements in place — which labs, which institutions, which domain
- Technical details of the data normalization and AI architecture
- Revenue model confirmed — is the lab side paid or reciprocal? Is the industrial side subscription or project-based?
- Any demonstrated results — has the platform identified a material improvement that was validated experimentally?
- Team size and hiring plans (3 founders; 3 job postings visible on YC profile, suggesting active hiring)
- Whether any patents or publications have been filed based on 83 Sciences' data-driven insights

---

## Competitive Landscape

| Competitor | Domain | Differentiation vs. 83 Sciences |
|---|---|---|
| Citrine Informatics | Materials AI SaaS | Works on customer's own data; does not aggregate unpublished data across labs |
| Kebotix | AI chemistry | Primarily catalysis; does not have multi-lab unpublished data model |
| Materials Project (LBNL) | Public materials database | Published data only; open source; not discovery-oriented |
| Schrödinger | Computational chemistry | Primarily computational simulation; not experimental data aggregation |
| Radical.AI | Agricultural soil materials | Domain-specific; not multi-vertical |

83 Sciences is occupying a genuinely novel position: the aggregator of unpublished experimental failure data across multiple materials verticals. No competitor has clearly executed on this specific strategy.

---

## Founder Interview Questions

1. How do you get labs to share unpublished data that they may consider proprietary? What is the legal structure — who owns the data, who owns derivative insights, and who owns patents derived from analyzing that data?

2. Lab data is extraordinarily messy and non-standardized. What does the data capture process look like for a lab joining the platform — do they upload files, integrate instruments directly, or have data engineers come on-site to capture and structure their records?

3. Eric, you built "one of the first generative approaches for chemical experimental data" at MIT. What does that mean technically — generative in the sense of designing new molecules, or generative in the sense of completing incomplete experimental records?

4. What would constitute proof of concept for 83 Sciences — is it a specific predictive accuracy milestone, a specific commercially validated material improvement, or something else? And how far are you from that milestone?

5. The battery materials vertical is the most commercially urgent. Are there specific battery chemistry domains — lithium-sulfur, sodium-ion, solid-state electrolytes — where you have the deepest data relationships already?

6. Ian, you worked inside Sila Nanotechnologies — a company whose entire value is in proprietary materials data and IP. How are you thinking about the competitive dynamics with companies like Sila who might see 83 Sciences as either a threat or a potential partner?

7. What happens if a large research funder — the DOE, the Bill & Melinda Gates Foundation, a national laboratory — decides that unpublished experimental data should be part of the public commons and mandates data sharing as a condition of grants? Does that help or hurt your model?

8. The four verticals — energy storage, critical minerals, catalysis, life sciences solid forms — are quite diverse. Are you starting with all four simultaneously or focusing on one, and what determines the priority?

9. Lab data often contains intellectual property that is pre-patent — unpublished synthesis conditions that could be patentable. How do you handle the situation where data a lab shares with you reveals something patentable, and the question of who files the patent?

10. What is the 5-year outcome that constitutes success for 83 Sciences? Is it the number of lab partnerships, the number of commercially validated material improvements, the amount of patent royalty income, or the licensing revenue from industrial customers?
