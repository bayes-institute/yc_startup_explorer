# LATO Investment Memo

**Batch:** S26 | **Stage:** Early | **Team:** 2 | **Location:** San Francisco, CA
**Tagline:** Agent-native research and simulation platform for investors
**Website:** https://www.latolabs.io/

---

## 1. Industry Reality and Underlying Pain

Private equity and growth equity investing is, at its core, an information arbitrage game. The investor who best understands a market wins on both entry (thesis conviction) and exit (portfolio support). That understanding is built through commercial due diligence: expert calls, customer surveys, market sizing, and competitor mapping.

Today this process is structurally broken. A formal commercial study from a top-tier provider (Bain, AlixPartners, Gartner) costs $150,000–$400,000 and takes 6–12 weeks. Sourcing experts and customers requires weeks of cold outreach through GLG and Tegus, which charge $1,000–$2,500 per hour for expert calls. Each study starts from scratch with no institutional memory across deals. For smaller funds (sub-$500M AUM), the cost-benefit rarely justifies formal diligence, so conviction is built on incomplete information. AI-assisted research today means an analyst pasting documents into ChatGPT: unstructured, non-repeatable, and disconnected from primary interview data.

The result: investment teams make billion-dollar decisions with research pipelines that have not meaningfully evolved since the pre-internet era.

---

## 2. Why This Problem Deserves a Company Now

**Voice AI at scale.** LLM-powered voice agents can now conduct structured interviews in any language, at any hour, at near-zero marginal cost. Recruiting 200 expert interviews no longer requires a significant budget; it is now an infrastructure problem rather than a human capital problem.

**Synthetic market models.** Advances in agent reasoning and simulation allow a grounded model of a market to run counterfactual scenarios (pricing changes, new entrants, regulatory shifts) in ways that static reports cannot. This transforms diligence from a point-in-time deliverable into a live, queryable asset.

**Fund knowledge fragmentation.** As deal velocity increases and teams grow more distributed, the tribal knowledge accumulated across previous deals sits in PDFs, Notion pages, and individual analysts' heads. A product that integrates proprietary fund knowledge with fresh primary research addresses a real operational pain that grows with AUM.

---

## 3. What Customers Did Before

Before LATO, investment teams assembled commercial diligence through one or more of:

- **Expert networks (GLG, Tegus, AlphaSights):** $1,000–$2,500 per hour. A typical sprint of 15–20 calls costs $20,000–$50,000 in fees plus 2–3 weeks of scheduling.
- **Traditional consulting studies:** $150,000–$400,000 and 6–12 weeks for a structured commercial assessment. Rarely justified for screener-phase work.
- **Junior analyst legwork:** Associates manually searching LinkedIn, industry reports, company websites, and news. Low cost, high time, inconsistent quality.
- **Proprietary surveys via SurveyMonkey or Qualtrics:** Require a pre-existing panel, take weeks, and produce static outputs that cannot be queried or scenario-tested.
- **Synthesis tools (Perplexity, ChatGPT):** Useful for desk research but cannot conduct primary interviews or integrate proprietary fund data.

None of these approaches are fast, cheap, and high-quality simultaneously. LATO is attempting to collapse that triangle.

---

## 4. Product Mechanics

LATO is described as an agent-native research and simulation platform. Based on available public information, the product operates in three stages.

**Stage 1 — Primary Interview Engine:** LATO sources and interviews verified domain experts, customers, and operators in any language at scale. Each interview yields a recording, transcript, and automated thematic analysis. The process appears to be conducted via AI agents rather than human researchers, dramatically compressing time and cost.

**Stage 2 — Study Synthesis:** Interview data is combined with thousands of public documents (industry reports, news, filings, regulatory data) and the fund's proprietary knowledge base (past deal memos, sector theses, portfolio company data) into a unified commercial study. This creates a single queryable research artifact.

**Stage 3 — Market Simulation:** The synthesized study becomes a live model of the market. Users can run scenarios, ask direct questions, and track how market dynamics evolve over time. This transforms a static deliverable into an interactive, replayable simulation.

The platform emphasizes data security: encryption in transit and at rest, no training on customer data, SOC 2 and ISO 27001 in progress, GDPR compliance.

---

## 5. Key Wedge and Differentiation

LATO's wedge is the integration of primary voice interviews with public data synthesis and market simulation, a combination no current point solution offers:

- Expert networks (GLG, Tegus) provide experts but not synthesis or simulation.
- Research firms (Gartner, IDC) provide synthesis but not bespoke primary interview programs at speed.
- AI assistants (Perplexity, ChatGPT) provide public data synthesis but not primary research or proprietary integration.
- Survey tools (Qualtrics) provide structured surveys but not expert sourcing, AI synthesis, or simulation.

The ElevenLabs Grants imagery on the website suggests LATO is leveraging ElevenLabs for voice AI infrastructure. Fund-specific knowledge integration creates lock-in: the more deals a fund runs through LATO, the more institutional memory accumulates, making switching costly.

---

## 6. Customer Profile

**Primary buyer:** Investment professionals at private equity, growth equity, and venture capital firms. The economic buyer is typically a Partner or Principal; the day-to-day user is a VP or Senior Associate.

**Sweet spot customer characteristics:**
- Fund size: $100M–$5B AUM (large enough to spend on diligence, not so large as to have bespoke in-house research teams)
- Deal velocity: 5–20 deals per year requiring at least screener-level commercial diligence
- Sector focus: generalist or TMT funds where market dynamics change rapidly
- Geography: Global, given LATO's multi-language interview capability

**Secondary buyers (expansion path):**
- Corporate strategy and M&A teams at large enterprises conducting acquisition diligence
- Portfolio company teams needing competitive intelligence and customer research post-investment

---

## 7. Business Model and Pricing

Pricing is not publicly disclosed. Based on the product positioning and comparable vertical AI research platforms, likely pricing structures include:

- **Per-study pricing:** $10,000–$50,000 per commercial study, a fraction of the $150,000+ traditional alternative
- **Annual subscription with usage tiers:** Per-seat or per-fund subscription with included study credits and additional usage billed on consumption
- **Enterprise fund agreements:** Custom contracts for larger funds wanting unlimited access, proprietary data integration, and dedicated support

The traditional commercial diligence market (expert networks plus consulting studies) represents tens of billions of dollars annually globally. LATO should price relative to what customers currently pay, not relative to AI tool costs.

---

## 8. Competitive Landscape

**Partial overlaps with no full equivalent:**

- **Tegus / AlphaSights / GLG:** Expert networks with large panels but no AI synthesis or market simulation. Tegus has made moves toward AI-powered transcript analysis, the most credible near-term competitive response.
- **Research firms (Bain, McKinsey, Gartner):** Full-service commercial diligence at 10–100x the cost and weeks-long timelines.
- **Perplexity / Consensus / Elicit:** AI-powered research tools focused on public data. No primary interview capability, not built for investment workflows.
- **Grata / Affinity / Visible:** Deal flow and portfolio management tools adjacent to investor workflows but not overlapping on commercial research.

The gap LATO fills: no current competitor offers AI-powered primary voice interview execution, synthesis with proprietary fund knowledge, and interactive market simulation delivered in hours at a fraction of incumbent pricing.

---

## 9. Expansion Path

**Phase 1 (Current):** Land with PE/VC funds on commercial diligence for new deals. Prove time-to-insight and research quality.

**Phase 2:** Expand to portfolio support: competitive intelligence, customer research, and market tracking for portfolio companies on an ongoing basis. Converts a per-deal product into recurring subscription revenue.

**Phase 3:** Corporate M&A and strategy teams at Fortune 500 companies. Same pain, larger deal sizes, longer sales cycles.

**Phase 4:** Financial services broadly: equity research, credit analysis, hedge fund market intelligence. The simulation layer has particular appeal for investors who want to model market participant behavior.

**Data network effect:** As LATO runs more studies, its expert and customer panel compounds. Historical simulation data across sectors enables benchmarking. Panel depth becomes a defensible asset that grows with usage.

---

## 10. What Is Missing from Public Data

- **Actual pricing and revenue:** No public pricing page, no revenue figures. Entirely opaque.
- **Interview panel size and sourcing methodology:** How LATO recruits verified domain experts and customers is the central quality question and is not disclosed.
- **Simulation methodology:** What model underpins the market simulation, whether it is probabilistic or agent-based, and how it is validated against real-world outcomes.
- **Customer count and names:** No disclosed customer references or case studies.
- **Quality benchmarks vs. incumbent studies:** No head-to-head comparison data against major consulting firm outputs.
- **LP compliance stance on AI-generated research:** Whether AI-generated primary research satisfies institutional LP fiduciary standards is unclear.
- **Data privacy for interview participants:** Consent and data handling for hundreds of AI-interviewed experts and customers raises GDPR and regulatory questions.

---

## 11. Founder Interview Questions

1. Walk me through the full mechanics of how you source and verify the experts and customers you interview. What makes your panel genuinely representative versus a convenience sample from LinkedIn or professional databases?

2. How do you validate the quality of an AI-conducted voice interview against a human-conducted expert call? What is your internal benchmark, and have you run blind comparisons where a fund team evaluated both without knowing the source?

3. What is the simulation engine built on, how does the market model actually work, and how do you prevent it from hallucinating market dynamics that are not grounded in what interview respondents actually said?

4. Which fund types have been most receptive so far, and what objection do you hear most frequently from funds that pass: is it quality skepticism, compliance concern, or price?

5. You mention integrating a fund's proprietary knowledge base. What does that data pipeline look like in practice, and how do you handle the sensitivity of a fund's thesis notes and past deal data in your infrastructure?

6. The ElevenLabs Grants imagery suggests you are leveraging their voice AI infrastructure. How dependent is your core differentiation on a third-party voice layer, and what is your strategy if that API changes or a competitor builds equivalent capability directly?

7. Expert networks like Tegus are actively building AI transcript analysis and research synthesis. What is the specific capability they cannot replicate within 18 months given their existing panel assets and engineering resources?

8. How does your pricing model work: are you selling per-study, per-seat, or against a committed annual contract, and what has been your average selling price to date?

9. Institutional LP compliance is an emerging concern in PE diligence workflows. Have you engaged with any fund LP advisory boards or compliance teams about whether AI-generated primary research satisfies their fiduciary standards?

10. What is the long-term vision for the simulation layer: are you building toward a real-time live market intelligence product, or is the simulation primarily a better way to communicate the findings of a point-in-time study?
