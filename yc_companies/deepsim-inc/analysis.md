# Investment Memo: DeepSim, Inc.

**Prepared:** August 2026
**Batch:** YC S24
**Stage:** Seed (Post-YC)
**Location:** San Francisco, CA
**Website:** https://www.deepsim.io

---

## 1. Executive Summary

DeepSim is building AI-powered physics simulators for semiconductor chip design, starting with thermal simulation — the most acute bottleneck in next-generation AI chip development. The company is a team of four Stanford Electrical Engineering PhDs with deep backgrounds in semiconductor fabrication, IC design, and nanoscale thermal modeling. Their first product is the only thermal simulator purpose-built for AI chip design constraints, and they are validating with Intel.

The opportunity is substantial: as AI chips push power densities beyond the limits of traditional thermal models, every major semiconductor company faces the same simulation crisis. Current tools (FEM-based solvers like ANSYS, COMSOL) take days to weeks per design iteration. DeepSim claims 1000x speed improvements with comparable accuracy by combining GPU-accelerated physics with trained neural network surrogates. Validation with Intel is a significant early indicator of real product-market fit in a notoriously demanding customer environment.

**Preliminary View:** High Conviction for Continued Monitoring. The team is exceptionally well-credentialed, the problem is acute and well-understood by the target buyer, and the Intel relationship is a genuine differentiation signal. This is the type of deep tech seed to follow into a Series A.

---

## 2. Company Overview

| Field | Detail |
|---|---|
| Founded | 2020 (incorporated); productizing since ~2023 |
| Batch | YC S24 |
| Team Size | 4 |
| Funding | YC standard + Lux Capital (visible in site imagery) |
| YC Partner | David Lieb |
| Validation | Intel (active validation partnership) |

DeepSim was formally founded in 2020 but entered YC in Summer 2024, suggesting years in research mode before productizing. All four founders (Connor McClellan, Alexander Gabourie, Chuck Koroglu, and Fiona Wang) are Stanford EE PhDs, making this one of the most domain-specific founding teams in the YC portfolio. Lux Capital's logo appears in the website imagery, indicating a relationship or funding involvement with a top-tier deep-tech investor.

---

## 3. Problem and Market Opportunity

**The Problem:** AI chip design is hitting a thermal wall. Modern AI accelerators (NVIDIA H100, AMD MI300, custom ASICs at hyperscalers) operate at power densities that generate enormous heat. Thermal management has become a first-order design constraint, yet the simulation tools available to chip designers are decades old.

Traditional FEM thermal simulators: take days to weeks per simulation run for complex chip geometries; cannot handle multi-scale physics simultaneously; require highly specialized engineers to configure; cannot integrate into AI-driven design automation flows that require rapid iteration. Thermal bottlenecks discovered late in the design process can cost $10M-$100M+ in chip re-spins.

**The Market:**
- Global EDA market: approximately $14B growing at 8-10% CAGR
- AI chip design spending (internal + tooling): estimated $50B+ across hyperscalers and fabless companies by 2026
- Point solution for thermal simulation initially, expanding to full multi-physics simulation suite

**Why Now:** The AI infrastructure buildout has collapsed design iteration timelines. GPU compute costs have dropped enough to make AI surrogate models economically viable. The talent to build these systems is now available.

---

## 4. Product and Technology

DeepSim's architecture combines three layers:

**AI Neural Network Surrogates:** Trained on simulation data to predict thermal behavior orders of magnitude faster than physics solvers.

**GPU-Accelerated Simulation Pipeline:** Custom GPU kernels that accelerate underlying physics computation, enabling 1000x larger simulation domains than current tools.

**Multi-Scale Resolution:** Simultaneous nano-to-macro scale simulation — from transistor-level heat generation to package-level thermal dissipation — in a unified framework.

**Key Claims:**
- 1000x faster than FEM-based tools for equivalent accuracy
- 1000x larger simulation domains enabling full-chip thermal analysis
- Automated setup reduces specialist engineering hours
- Validated against Intel internal thermal models

**Key Technical Risk:** AI surrogate models for physics simulation interpolate well but extrapolate poorly. Designs outside the training distribution may produce confidently wrong predictions. Robust uncertainty quantification and out-of-distribution detection are critical for trust in high-stakes design contexts.

---

## 5. Business Model and Monetization

DeepSim's likely business model follows the EDA industry standard:
- **Annual License (seat-based or compute-based):** Per engineer seat or per simulation job, potentially with a cloud consumption component
- **Enterprise Site License:** Large semiconductor companies negotiate licenses covering entire design teams
- **Cloud SaaS:** Simulation-as-a-service for customers who prefer not to operate on-premise

EDA software commands strong pricing power: ANSYS, Synopsys, and Cadence all have EBITDA margins above 30%, with leading tools licensed at $50K-$500K+ per seat-year in high-end simulation. A validated thermal simulator at a fraction of legacy tool costs could command $25K-$100K per seat-year while still delivering enormous customer value. No public pricing or ARR has been disclosed.

---

## 6. Traction and Validation

**Green Flags:**
- Intel validation partnership: Intel is the world's second-largest semiconductor company and famously demanding in supplier evaluations. Validation at Intel means the product has passed initial technical review by engineers who understand thermal simulation at the highest sophistication level
- All-Stanford-EE-PhD team: domain expertise is irreproachable; the founders have personally solved the problem they are automating
- Lux Capital association: Lux is a top-tier deep-tech fund with strong semiconductor deal flow — their involvement is a quality signal
- YC S24 selection from a research-stage company signals compelling product path

**Concerns:**
- No disclosed paying customers beyond Intel validation
- Founded in 2020 but YC in 2024 — 4 years to reach this point may indicate slower-than-ideal commercial velocity or prolonged research phase
- 4-person team (all technical) raises go-to-market hiring questions
- Minimal public marketing materials suggest early-adopter sales mode only

---

## 7. Competitive Landscape

**Incumbent EDA/Simulation Giants:**
- **ANSYS Mechanical/Fluent:** Gold standard FEM-based thermal simulation; extremely accurate but slow and complex
- **Cadence Celsius:** Chip-level thermal simulation integrated in Cadence suite; still FEM-based
- **Synopsys PrimeTherm:** Thermal analysis integrated into Synopsys signoff flow
- **Siemens EDA (FloTHERM):** Package and system-level thermal simulation

**AI-Enhanced Simulation Startups:**
- **Neural Concept:** Geometry-based neural simulation (aerodynamics/thermal) — more general-purpose, less semiconductor-specific
- **Inductiva.ai:** Cloud-based physics simulation with ML acceleration — general purpose

**DeepSim Differentiation:**
- Semiconductor-specific from day one: training data, model architecture, and workflow purpose-built for chip design, not adapted from general physics simulation
- Multi-scale capability is technically differentiated vs. competitors who handle one scale at a time
- Founder domain expertise creates a training data and model quality advantage that generalist AI simulation companies cannot easily replicate
- Intel validation relationship provides both credibility and an ongoing dataset advantage

---

## 8. Team Assessment

**Connor McClellan (CEO):** Stanford EE PhD. Background in semiconductor design systems. Self-described as solving "the frustrating parts of my PhD" — a classic founder-market fit signal. CEO role suggests commercial orientation alongside technical depth.

**Alexander Gabourie:** Stanford EE PhD specializing in nanoscale thermal simulations with over a decade of semiconductor industry experience. This is the core domain expert — nanoscale thermal physics is exactly the bottleneck being solved.

**Chuck Koroglu:** Stanford EE PhD with semiconductor engineering and physics modeling of integrated circuits background. Explicitly focused on transforming engineering simulations.

**Fiona Wang:** Stanford EE PhD. Exact specialization not publicly detailed, but completes a four-PhD team from the same program with varied backgrounds.

**Assessment:** Exceptionally well-qualified technical team. The risk is the mirror image of that strength: four PhDs with deep technical expertise may underprioritize sales, go-to-market, and customer success. Hiring a VP of Sales or semiconductor industry BD executive is likely the most important next hire.

---

## 9. Risks and Mitigants

| Risk | Severity | Mitigant |
|---|---|---|
| Accuracy/trust gap in production chip design | High | Intel validation ongoing; uncertainty quantification development critical |
| Long EDA procurement cycles (18-36 months) | High | Intel relationship as reference; potential to land hyperscaler AI chip teams |
| EDA incumbents acquire or replicate | High | Deep semiconductor domain expertise takes years to replicate |
| Go-to-market capability gap | Medium | YC network, Intel reference, Lux Capital connections |
| Training data distribution limits | Medium | Ongoing validation partnerships expand training data coverage |
| Team size (4 people) vs. product complexity | Medium | Deep technical leverage on a narrowly defined initial problem |
| Customer concentration (Intel as anchor) | Low-Medium | Intel reference opens doors across fabless/IDM universe |

---

## 10. Investment Thesis

**Bull Case:** DeepSim becomes the standard thermal simulation layer for AI chip design at hyperscalers and leading fabless companies. The thermal product expands into full multi-physics simulation (EM, mechanical stress, fluidics), and the company builds the AI-native EDA platform that displaces legacy FEM-based tools for the next generation of design engineers. Outcome: $500M-$2B acquisition by ANSYS, Cadence, or Synopsys, or growth to a standalone EDA company with $100M+ ARR.

**Bear Case:** EDA incumbents release AI-accelerated versions of their existing thermal tools before DeepSim reaches material revenue scale. Intel validation does not convert to a paid contract, and sales cycles at other targets are too long to sustain without additional capital. Modest acqui-hire outcome.

**Key Variables to Monitor:**
- Conversion of Intel validation to paid contract and ARR
- Announcement of additional semiconductor company customers (fabless, IDM, or OSAT)
- Series A raise and investor quality
- Publication of performance benchmarks vs. ANSYS/Cadence
- Go-to-market hiring (sales/BD leadership)

---

## 11. Recommendation

**Rating:** HIGH INTEREST — Track for Series A Participation

DeepSim has one of the most compelling team-problem fit combinations in this review cohort. Four Stanford EE PhDs who spent years solving a problem that is now the critical bottleneck in the world's most important hardware buildout — AI chip design — is a strong foundation. The Intel validation is a meaningful data point, not a vanity metric.

**Recommended Action:** Schedule a deep technical and commercial conversation, understand the Intel engagement scope and timeline to paid contract, and assess the team's sales motion. If Intel converts to a paid contract and the team can articulate a path to 3-5 additional semiconductor customers, this should be a priority investment at Series A.

---

## Founder Questions

1. What is the exact scope of the Intel validation — what specific chip thermal problems are you solving for them, what metrics are they evaluating, and what is the expected timeline to a paid contract?

2. How accurate is your model in out-of-distribution scenarios — designs significantly different from your training set — and how do you handle uncertainty quantification to prevent overconfident wrong predictions?

3. What is your go-to-market strategy for reaching major AI chip customers (AMD, NVIDIA, Google, Microsoft, Meta, Amazon) — direct sales or through the EDA ecosystem?

4. At what price point and packaging do you expect to sell the initial thermal simulation product, and what is your model for expanding from thermal to multi-physics simulation over time?

5. What prevents ANSYS from releasing an AI-accelerated version of their thermal solver in the next 12-18 months that closes the speed gap you currently have?

6. How does your tool integrate into existing EDA flows — is it standalone, or does it plug into Cadence/Synopsys design environments, and how critical is that integration for adoption?

7. What training data do you use — primarily synthetic simulation data, real chip design data from partners, or a combination — and how do you handle IP/confidentiality when training on customer chip data?

8. The team is 4 technical PhDs — what are your plans for commercial hiring, and who is currently owning the sales and customer success motion?

9. What is the total addressable market for thermal simulation specifically vs. multi-physics simulation broadly, and how did you arrive at that estimate?

10. What would the business look like in 5 years if you stay focused only on thermal simulation vs. expanding to a full multi-physics suite — and which path do you believe is right?
