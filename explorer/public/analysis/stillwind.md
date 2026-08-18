# Stillwind -- VC Investment Memo

**Batch:** W25 (Winter 2025) | **Stage:** Early | **Location:** Zurich, Switzerland | **Team:** 4
**Tagline:** Electrical Engineering Components Companion
**Website:** https://stillwind.ai

---

## 1. Industry Reality and Underlying Pain

Electrical engineering is one of the last major engineering disciplines without a modern software development experience. A software engineer writes code, runs it instantly, sees the result, and iterates in a tight feedback loop -- from idea to validation in minutes. An electrical engineer designs a circuit, searches for components across fragmented distributor catalogs, manually reads datasheets to verify specifications, validates compatibility through spreadsheets or tribal knowledge, orders components with 8-20 week lead times, and discovers integration problems on a physical prototype weeks after the design decision was made.

The component selection step alone is a notorious time sink. Finding the right microcontroller, power regulator, RF module, or sensor for a given design requires:

**Knowing the right search terms.** Distributor catalogs (Digi-Key, Mouser, Arrow) are organized around manufacturer part numbers and coarse-grained taxonomies, not engineering intent. Searching for a BLE SoC with sub-1mW sleep current and hardware AES requires knowing the specific terminology each distributor uses, which may not match the engineer's natural language description.

**Reading datasheets.** A datasheet for a mid-complexity IC is typically 50-200 pages. An engineer searching for the right component may need to read 5-15 datasheets before finding one that meets all requirements. This is a multi-hour exercise for a single component category.

**Cross-referencing alternatives.** When a chosen component goes end-of-life, is out of stock, or fails qualification testing, engineers must find a pin-compatible or functionally equivalent alternative -- a process that is entirely manual today and frequently takes days.

**BOM building.** Assembling a bill of materials for a complete board requires doing the above search process for every component on the board, then verifying that all components work together (power domains, logic levels, timing requirements, footprint compatibility).

The result: hardware development cycles are measured in months and years when they could be measured in weeks. A single missed component specification can invalidate a board design, costing tens of thousands of dollars in re-spins. The engineers performing this work are among the most expensive technical talent in the world (senior EEs command $150K-$300K+ salaries), and a meaningful fraction of their time is consumed by work that is, in principle, automatable.

---

## 2. Why This Problem Deserves a Company Now

**LLMs can now reason over technical specifications.** The ability to understand a query like a BLE air-quality sensor board with charging and decompose it into specific, verifiable component specifications is a task that modern LLMs can perform with sufficient accuracy to be useful -- not perfect, but good enough to dramatically accelerate the search process. This was not meaningfully possible before 2023-era LLMs.

**Semiconductor content is becoming digitizable at scale.** Manufacturers publish millions of datasheets in PDF format. Modern PDF parsing, table extraction, and structured information retrieval techniques can now extract machine-readable specifications from previously unstructured datasheet content. Building a high-quality structured component database is now feasible for a small technical team in a way it was not five years ago.

**Hardware development is accelerating as AI demand for custom silicon grows.** AI chips, edge inference hardware, IoT sensors, and wearable devices are all experiencing investment booms. Companies that previously would have been software-only are now building custom hardware. The demand for electrical engineering support is growing faster than the supply of experienced EEs.

**The team is uniquely positioned at the intersection of CS and EE.** The four ETH Zurich CS founders bring a technical foundation that most EE tool startups lack -- they can build the AI and ML components of the platform without outsourcing core technical work. ETH Zurich is one of Europe's premier technical universities, particularly in systems, networks, and applied ML.

---

## 3. What Customers Did Before

Without Stillwind, electrical engineers searching for components use:

**Digi-Key, Mouser, Arrow (distributor search):** The default search experience. These sites have millions of parts but primitive search -- primarily by parametric filters (voltage, current, package type) from dropdown menus. They do not support natural language queries, cannot reason about design intent, and return undifferentiated lists of thousands of components with no intelligent ranking.

**Octopart, IHS Markit, Z2Data (aggregator tools):** Distributor-agnostic parts search and supply chain risk tools. Better than individual distributor sites for cross-distributor search, but still fundamentally parametric and not AI-native.

**Datasheet reading (PDF):** The fallback for any specification question not captured in the distributor database. Engineers download PDFs, use Ctrl+F or manually read to find specific specs. For complex ICs with 100+ page datasheets, this is genuinely painful.

**SnapEDA and UltraLibrarian (CAD library tools):** Provide schematic symbols and PCB footprints for components, but are not discovery or specification tools.

**Google plus Reddit plus EE Stack Exchange:** Engineers frequently resort to web search combined with community forums to find component recommendations. Effective for common use cases, slow and unreliable for unusual or cutting-edge requirements.

**Colleague tribal knowledge:** In established engineering organizations, component selection often depends on what the team has used before or what a senior engineer happens to know. This creates organizational knowledge dependency and makes scaling engineering teams difficult.

---

## 4. Product Mechanics

Stillwind describes a three-layer architecture toward autonomous electrical engineering.

**Layer 1 -- Data Foundation (current product):** A proprietary database of electronic components that is far more semantically rich than distributor catalogs. Stillwind extracts structured properties from datasheets and manufacturer data, building a knowledge base that can be queried semantically (natural language) as well as exactly (specific spec ranges). The company explicitly contrasts this with incumbent approaches: current databases of electronic parts know very little about their parts apart from the datasheet URL and use coarse-grained schemas. The search interface demonstrated on the website allows queries like MCU with JPEG encoder, CSI camera interface, >= 8 PWM channels -- a semantic specification query that returns relevant components with structured property comparisons.

**Copilot interface:** A natural language interface that can handle design-level prompts (Design a BLE air-quality sensor board with charging) and decompose them into specific component requirements, search the database, and return a candidate BOM with verified specifications. This is marked as BETA in the live product.

**Layer 2 -- Verification (roadmap):** Real-time digital simulation of circuit behavior, analog circuit modeling using ML, and firmware-in-the-loop testing. This layer would close the feedback loop that software engineers take for granted -- changes to a circuit design would produce immediate simulated feedback before a physical prototype is built.

**Layer 3 -- Intelligence (roadmap):** Spatial reasoning for component placement and routing -- the most technically ambitious layer. The company acknowledges this directly: language-based foundation models are inherently bad at spatial reasoning, which is necessary for placing and routing components. Any reasonable AI hardware engineering system needs a spatial intelligence layer, probably achievable with finetuned energy-based models.

The current product (Layer 1) is the wedge: it generates immediate value for any electrical engineer doing component search today, without requiring investment in the more ambitious simulation and intelligence layers.

---

## 5. Key Wedge and Differentiation

**Proprietary structured component database.** Stillwind's core asset is a component database that is semantically richer than anything publicly available. Building this database requires extracting and normalizing specifications across millions of datasheets -- a data-intensive, time-consuming process that becomes more valuable as it grows. A competitor cannot replicate this asset quickly; they must invest the same data-building effort, which takes years to match at parity.

**Semantic plus exact hybrid search.** Stillwind explicitly targets the limitation that incumbent search tools cannot simultaneously handle semantic queries (design intent expressed in natural language) and exact specification matching (>= 8 PWM channels, 3.3V logic level). This hybrid capability is the core technical differentiation -- it enables queries that are impossible on any incumbent platform.

**Staged roadmap creates strategic depth.** By articulating a clear path from search to simulation to spatial intelligence, Stillwind is building toward a platform that would eventually enable the entire EE design workflow within a single environment -- the EDA equivalent of what GitHub Copilot is doing for software. Each layer makes the previous layer more valuable and increases switching costs.

**ETH Zurich technical credibility.** In the EE tool market, technical credibility matters enormously. Engineers will not trust a tool with their designs unless they believe the tool's outputs are technically rigorous. Four ETH Zurich CS graduates with backgrounds in ML, systems, and applied research carry credibility that a pure marketing-led team could not easily replicate.

---

## 6. Customer Profile

**Current ICP:** Individual electrical engineers and small hardware teams (1-10 engineers) doing component selection for new product designs. These teams feel the datasheet-reading pain most acutely because they lack the organizational resources to build internal tooling or maintain component libraries.

**Expanding ICP:** Mid-size hardware companies (consumer electronics, IoT, industrial) with 10-50 person engineering teams. These organizations have formal BOM processes, component qualification requirements, and supply chain risk management needs -- all of which Stillwind's data layer can serve.

**Enterprise ICP (long-term):** Large semiconductor companies (Qualcomm, Texas Instruments, STMicroelectronics) and large OEMs (Apple, Samsung, Bosch) have formal EDA tool stacks. Stillwind's search and recommendation layer could integrate with existing EDA workflows (KiCad, Altium, Cadence) as a plugin or embedded service.

---

## 7. Business Model and Pricing

No pricing is publicly disclosed. The website is in beta and early access mode. Likely model evolution:

**Free and freemium (current):** Open access to build early user base and validate product-market fit.

**Per-seat SaaS subscription:** The natural model for a professional engineering tool. EDA software pricing benchmarks include KiCad (free and open source), Altium Designer ($4,000/year/seat), and Cadence Allegro ($20,000+/year/seat). Stillwind's natural price point is likely $500-$2,000/seat/year for individual engineers, with enterprise pricing for larger teams.

**Data and API access:** The proprietary component database could be licensed to other tool vendors (EDA platforms, supply chain risk tools, procurement systems) as a data product -- a B2B2B model that generates high-margin recurring revenue without requiring direct sales to every engineer.

**Component distributor partnerships:** Distributor referrals (when a user selects a component and clicks to purchase) could generate affiliate revenue from Digi-Key, Mouser, or Arrow. At meaningful scale, this is a non-trivial revenue stream.

---

## 8. Competitive Landscape

**Digi-Key, Mouser, Arrow (distributor incumbent):** Own the purchase transaction relationship. Have enormous component databases but primitive search. Stillwind's risk is that a distributor acquires or builds an equivalent search layer and bundles it with the purchase transaction.

**Octopart (Altium subsidiary):** The best-known parts aggregator, now owned by Altium. Has parametric search across distributors. Lacks semantic or NL search and AI-generated BOM capability. Altium's ownership signals that the large EDA players are aware of this problem space.

**Findchips, Z2Data, SiliconExpert:** Supply chain risk and component intelligence tools. More focused on supply chain analytics than design-time search. Different buyer (procurement vs. engineering) but adjacent market.

**AI-native EDA startups (Quilter, Celus, Flux.ai):** Emerging companies building AI-first PCB design tools. Some include component search features as part of a broader design workflow. These are the most direct competitive threat if they expand into the component search and BOM generation layer.

**Cadence, Synopsys, Mentor (large EDA):** The incumbent EDA oligopoly owns the high-end professional market. They have begun adding AI features but are historically slow to innovate at the UX layer. They are more likely acquirers than competitors at this stage.

---

## 9. Expansion Path

**Near-term (0-18 months):** Polish the search product to production quality -- improve semantic search accuracy, expand the component database coverage (more manufacturers, more component categories), add footprint compatibility checking, add BOM export to common formats. Activate a paid tier. Develop initial EDA integrations (KiCad plugin would access a large open-source community).

**Medium-term (18-36 months):** Build the verification layer -- even basic digital circuit simulation would be a major product milestone. Begin targeting mid-size hardware companies with enterprise deals. Explore distributor partnership and referral revenue. Build Altium and KiCad plugins to embed Stillwind search directly into the design environment where engineers already spend their time.

**Long-term:** The endpoint Stillwind describes -- autonomous electrical engineering -- is the equivalent of what Copilot and Devin represent for software: an AI system that can turn a high-level design intent into a complete, verified hardware design with minimal human iteration. If achieved, this would be one of the most valuable enterprise software products imaginable. Hardware design bottlenecks are among the primary limiters on AI chip and IoT device development timelines. Removing those bottlenecks is worth billions in development cost savings industry-wide.

An acquisition path is natural: Altium, Cadence, Synopsys, or a major distributor (Digi-Key, TTI) acquiring Stillwind's technology and team would accelerate their AI roadmaps significantly.

---

## 10. What Is Missing from Public Data

- **Pivot history.** The Augento launch (DeepSeek reinforcement fine-tuning as-a-service) predates the Stillwind product. This is a significant pivot from general ML fine-tuning services to EE-specific tooling. Understanding the pivot rationale and what was learned from Augento would clarify how committed the team is to the current direction.
- **Database coverage.** The proprietary component database is the core asset. How many components are currently indexed? How many manufacturers are covered? What is the quality of the extracted specifications relative to what an engineer would find by reading the datasheet manually?
- **User traction.** The site appears to be in beta. How many engineers are actively using the search tool? What is the average session depth?
- **Revenue.** No pricing or revenue disclosed. Understanding when Stillwind plans to monetize and what the fundraising runway looks like is important for timing risk.
- **EDA integration strategy.** The long-term value of the product depends on embedding it in engineers' existing workflows. Has Stillwind begun any conversations with KiCad, Altium, or other EDA vendors about integration, or is this entirely a standalone product for now?
- **Supplier data access.** Building a proprietary component database requires either scraping datasheet PDFs (which raises IP questions) or negotiating data partnerships with manufacturers. Understanding how Stillwind acquires component data, and whether there are legal risks in that approach, matters significantly.

---

## 11. Founder Interview Questions

1. Your previous YC launch was Augento, a DeepSeek reinforcement fine-tuning service -- a fundamentally different business. What specifically triggered the pivot to electrical engineering tools, what did you learn from Augento that you are applying at Stillwind, and what technology from Augento carried over into the current product?

2. The core product claim is that your component database is semantically richer than Digi-Key or Octopart. How many components are currently indexed, how many manufacturers are covered, and what is your data acquisition strategy -- are you scraping datasheets, partnering with manufacturers, or using some other approach? What are the IP and legal risks in that approach?

3. When you demo the copilot querying Design a BLE air-quality sensor board with charging, what is the actual accuracy of the output -- if a senior electrical engineer reviewed the generated BOM, what percentage of the component selections would they agree with, and where does the AI still make mistakes that would be caught in design review?

4. The staged roadmap (search to simulation to spatial reasoning) is compelling but spans many years of research. What is your fundraising strategy, and what are the specific milestones that each stage needs to hit before you can raise the capital to fund the next stage?

5. Linus's background is quantitative complexity theory and DRW; Lukas's is deep learning optimization at ETH Zurich; Hannes's is systems and libp2p; Josef's is networks, systems, and ML. None of you have a traditional electrical engineering background. How are you ensuring that the product accurately reflects how real EEs think and work -- and what mechanisms do you have to get deep domain feedback from experienced hardware engineers?

6. Octopart was acquired by Altium, and Altium was itself acquired by Renesas in 2023 for $5.9B. The large EDA players are clearly aware of the component intelligence opportunity. What is your strategy for differentiating from a well-resourced Altium and Renesas effort to build similar capabilities into their existing platform where engineers already spend their time?

7. How much of an electrical engineer's component search time would realistically be eliminated by your current product -- if a team of 10 engineers used Stillwind for every component search, what percentage reduction in component selection cycle time would you claim, and do you have any time-motion data from actual users that supports that claim?

8. The autonomous electrical engineering vision -- where an AI can go from design brief to complete, verified PCB -- is extraordinarily ambitious. Given that you are a 4-person team with finite capital, what is the minimum viable commercial product that generates enough revenue to fund the company's survival while you pursue the long-term vision?

9. Electrical engineering tools are used in highly regulated industries (aerospace, medical devices, automotive) where component specifications carry legal and safety significance. If your AI-generated component recommendation contains an error that leads to a design failure in a safety-critical application, what is your liability framework -- and how does that risk affect your enterprise sales strategy?

10. Your four founders are all ETH Zurich CS graduates -- an extraordinarily homogeneous founding team background. What blind spots do you believe that creates, and what specific steps have you taken to compensate -- either through hiring, advisory relationships, or user research -- to ensure the product reflects the full range of electrical engineering use cases rather than the narrow slice the team naturally understands?
