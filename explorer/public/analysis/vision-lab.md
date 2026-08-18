# Vision Lab -- Investment Memo

**Batch:** P25 | **Stage:** Seed ($6M led by Race Capital, June 2026) | **Team:** 11 | **Location:** San Francisco
**Founders:** James Kujareevanich (CEO, MIT MBA, McKinsey Ops), Zhichu Ren (CTO, MIT PhD robotics), Will Zhang (CPO, UPenn GRASP Lab, prev Greyscale AI)
**Website:** https://thevisionlab.ai

---

## 1. Industry Reality and Underlying Pain

Robotics foundation models face a structural data problem that has no parallel in language AI. Large language models were trained on internet-scale text data -- hundreds of billions of tokens scraped from books, web pages, and code repositories. This data existed, was accessible, and could be processed without physical infrastructure. Robotics models require something fundamentally different: video of embodied tasks performed by skilled humans in real physical environments, with structured annotations that capture not just what happened but how, why, and under what conditions.

The gap is staggering. The largest public robotics datasets contain millions of trajectories; the scale needed to train general-purpose physical AI systems is estimated in the billions. The even larger gap is the domain distribution problem: most available robotics data comes from controlled lab environments, tabletop manipulation setups, and research configurations that bear little resemblance to the variable, cluttered, tool-rich environments of real factories, warehouses, and production floors.

Factory and industrial environments are the highest-priority deployment target for physical AI -- labor bottlenecks in manufacturing are severe, the economic incentive for automation is enormous, and the complexity of industrial tasks (precision assembly, quality inspection, materials handling) is exactly where general-purpose robots will create the most value. Yet industrial environments are the most underrepresented in existing training data.

---

## 2. Why This Problem Deserves a Company Now

Three converging forces create the market now.

First, robotics foundation model development is accelerating dramatically. Multiple well-funded efforts -- Physical Intelligence, Apptronik, Figure AI, Agility Robotics, plus three of the Magnificent Seven tech giants with internal robotics programs -- are actively training general-purpose manipulation models and explicitly need real-world industrial training data at scale. Vision Lab reports being trusted by 4 of the top frontier AI labs, including 3 of the Magnificent Seven. This is not aspirational positioning; it is an active commercial relationship.

Second, transfer learning from human motion to robot motion has become the dominant paradigm for robotics model development. This paradigm specifically requires egocentric (first-person) video of skilled human task execution -- exactly what Vision Lab captures. The more human demonstrations of industrial tasks exist in the training set, the better robots can learn manipulation patterns and generalize across environments.

Third, the supply-side opportunity is unique. Industrial factories across Asia and Africa offer a combination of skilled workers, accessible facilities, and lower data collection costs than equivalent facilities in North America or Europe. Vision Lab has built the operational infrastructure to capture data in these environments -- a global factory network that took years to develop and cannot be replicated quickly by a competitor spinning up a copycat effort.

---

## 3. What Customers Did Before

Robotics AI labs and frontier tech teams building physical AI models had four options for training data:

1. **Collect data in-house with robot fleets:** Companies like Physical Intelligence and Figure AI operate their own robot fleets and collect proprietary data. This is capital-intensive ($100K+ per robot), slow, and produces data biased toward lab environments and the company's own hardware configurations.
2. **Use existing public datasets (Open X-Embodiment, DROID, Bridge Data v2):** These datasets are valuable but limited in scale, domain diversity, and industrial representation. They are quickly becoming saturated as the researcher community trains on them simultaneously.
3. **Commission academic data collection:** Partner with university robotics labs. This is slow, geographically limited, and does not provide factory-environment data at scale.
4. **Build an internal data collection network:** This requires 18-24 months and $5M-$20M in upfront investment before the first useful dataset is available.

None of these approaches provide factory-scale, industrial-environment, SOP-annotated data at the speed and diversity that foundation model training requires.

---

## 4. Product Mechanics

Vision Lab operates as an industrial data infrastructure company with two core components:

1. **Global factory data collection network:**
   - Operates in factories across Asia (primary) and Africa, with Latin America expansion underway.
   - Workers in partner factories wear egocentric cameras (first-person perspective) while performing normal production tasks. This captures how skilled humans interact with tools, components, and machinery in real operational conditions.
   - Exocentric cameras capture broader factory context -- environment, workflow sequencing, tooling layouts, and operating conditions.
   - The network spans 50+ industries and is designed for continuous, at-scale data collection.

2. **Annotation and structuring pipeline:**
   - Raw video is combined with SOP-level process knowledge (standard operating procedures that define the correct sequence and method for each task).
   - Proprietary VLMs (vision-language models) combined with human-in-the-loop annotation produce high-density action labels -- not just what action occurred but the intent, context, and task phase.
   - Output datasets include paired egocentric and exocentric footage with structured task annotations.

Datasets are delivered to frontier AI labs and robotics companies for pre-training, fine-tuning, and reinforcement learning from human demonstration.

**Long-term deployment bridge:** The factory network is designed not just for data collection but to become part of the deployment infrastructure for physical AI. Factories represented in training datasets are candidate environments for early robot deployment, creating a natural commercial bridge from data customer to deployment partner.

---

## 5. Key Wedge and Differentiation

The operational moat is the primary differentiation and the hardest thing to replicate. Vision Lab operates one of the largest industrial data collection networks across Asia and Africa. Building this network required: establishing trust relationships with factory operators across multiple countries, training and equipping human demonstrators in production environments, developing annotation pipelines capable of handling the complexity and variability of real industrial tasks, and building the logistics and data management infrastructure to move large volumes of video data from factory floors to AI lab data pipelines.

This took years and represents a structural advantage that a well-funded competitor cannot eliminate simply by writing a check. The network effects compound: more factories produce more data diversity, which produces better models, which attracts more lab customers, which funds more factory expansion.

The frontier lab validation -- trusted by 4 of the top frontier AI labs, including 3 of the Magnificent Seven -- is both a commercial signal and a moat reinforcement. These customers have compared Vision Lab's data quality against alternatives and chosen to pay for it.

The founding team combines technical depth (Zhichu Ren's MIT PhD in robotics, Will Zhang's UPenn GRASP Lab background and founding engineer experience at Greyscale AI) with operational and commercial capability (James Kujareevanich's MIT MBA and McKinsey operations consulting background). This is a genuinely cross-functional founding team for a business that requires both technical quality and operational execution at global scale.

---

## 6. Customer Profile

**Primary:** Frontier AI labs and robotics companies training general-purpose physical AI models. Specific profile: organizations with post-training budgets, active manipulation model development programs, and data partnerships as a recognized budget line item. The three Magnificent Seven tech giants and frontier robotics companies (Physical Intelligence, Figure, Boston Dynamics, Agility) are the natural buyers.

**Secondary:** Industrial robotics companies deploying specific-purpose robots that need real-world fine-tuning data. A company deploying robotic assembly for electronics manufacturing needs training data from electronics assembly environments -- Vision Lab's factory network can provide this with appropriate domain targeting.

**Tertiary (future):** Factory operators themselves who want to deploy AI-assisted automation and need the data pipeline to support it. This customer expands Vision Lab's addressable market from AI training to AI deployment.

---

## 7. Business Model and Pricing

Vision Lab sells data to frontier AI labs, likely through a combination of:

1. **Dataset licenses:** One-time or annual licenses for specific domain datasets (e.g., electronics assembly from Asian factories, automotive component handling). Pricing benchmarks in the AI training data market for high-quality specialized data range from $100K to $10M+ depending on volume and exclusivity.
2. **Data subscription and pipeline access:** Ongoing data delivery agreements where Vision Lab provides a continuous stream of new industrial demonstrations as the factory network expands. This creates recurring revenue tied to training pipeline needs.
3. **Custom collection contracts:** Frontier labs or robotics companies with specific environment or task requirements commission Vision Lab to instrument specific factory types or task categories.

The $6M seed round from Race Capital is being used to expand the global factory network, scale the data pipeline infrastructure, and grow engineering and operations teams.

---

## 8. Competitive Landscape

**Direct competitors:**
- **Scale AI / Appen:** Large-scale data labeling and collection businesses. General-purpose, not specialized in industrial egocentric video. Lack the operational factory network infrastructure.
- **Physical Intelligence (Pi) internal data team:** Pi collects its own robot demonstration data, but this is proprietary and not sold externally. As a potential customer, they are also a potential competitor if they decide to monetize their data collection infrastructure.
- **Hugging Face / Open X-Embodiment consortium:** Open-source robotics data collaborations. Not commercial competitors but they expand the free alternatives available to lab customers.

**Moat vs. competition:** Vision Lab's operational factory network in Asia and Africa is not replicable by a software company or a domestic US data collection effort. Scale AI could theoretically build this network but would require years and billions in operational investment. The question is whether Scale AI or a similarly well-capitalized competitor decides the industrial robotics data market is large enough to justify that investment.

**Market timing risk:** The industrial robotics data market is nascent -- Vision Lab is early, which means the moat is real but market validation is still being established.

---

## 9. Expansion Path

**Near-term:** Scale the global factory network to expand domain coverage (more industries, more task types, more geographies). Each new industry vertical is a new dataset product that expands the catalog available to AI lab customers.

**Medium-term:** Build the annotation platform as a standalone product. The proprietary VLM plus human-in-the-loop annotation pipeline that Vision Lab developed for internal use is likely valuable as a service to robotics companies that have their own data collection but lack structured annotation capability.

**Long-term -- deployment infrastructure:** Vision Lab's most significant long-term opportunity is becoming part of the deployment stack, not just the training stack. As robotic systems are deployed in factories, those factories need ongoing fine-tuning data, safety monitoring, and performance feedback loops. Vision Lab's factory network positions it to provide this continuous data flywheel -- a fundamentally different and more defensible business than one-time dataset sales.

**Data network effects:** The more factory environments Vision Lab instruments, the more useful the dataset is for training general-purpose robots. This creates a compounding data flywheel: better datasets attract better lab customers who fund more factory expansion who improve the dataset further.

---

## 10. What Is Missing from Public Data

1. **Dataset pricing and contract structure:** Actual dataset pricing (per-terabyte, per-task-category, per-domain) is not disclosed. Understanding whether this is a $1M/year business or a $10M/year business at current scale is critical.
2. **Annotation quality benchmarking:** How does Vision Lab's annotation quality compare to academic datasets (Open X-Embodiment) on standardized robotics tasks? Are there published or customer-validated quality metrics?
3. **Factory network scale:** How many factories, how many workers, and how many hours of video per month is the current network producing? This determines how quickly the dataset catalog can expand.
4. **Exclusivity arrangements:** Are any datasets sold exclusively to specific frontier labs, or are all datasets non-exclusive? Exclusivity commands higher prices but limits total addressable customers for that dataset.
5. **Data governance and worker consent:** Collecting egocentric video from factory workers in Asia and Africa raises worker consent, data privacy, and labor practice questions. How does Vision Lab structure consent, compensation, and data rights for the workers whose demonstrations form the training data?
6. **Competition from robot hardware companies:** If Agility Robotics, Figure AI, or Boston Dynamics decides to monetize their proprietary training data to competitors, Vision Lab's third-party positioning faces pressure.

---

## 11. Founder Interview Questions

1. You report being trusted by 4 of the top frontier AI labs, including 3 of the Magnificent Seven. Can you describe the nature of these relationships -- are these paid data contracts, research partnerships, or evaluation arrangements, and what is your current annual contract value with these customers?

2. Your factory network spans Asia and Africa. How many factories are currently instrumented, how many hours of new egocentric video are you capturing per month, and what is the annotation throughput of your VLM-plus-human pipeline?

3. Data governance is a significant concern when collecting egocentric video from factory workers in developing economies. How do you structure informed consent, worker compensation, and data rights, and have you faced any regulatory or labor practice challenges in your operating regions?

4. Your long-term vision is to have the factory network become part of the physical AI deployment infrastructure, not just training. What does that transition look like commercially -- do you see yourself becoming a robot deployment partner, a factory AI vendor, or something else?

5. Scale AI and similar well-capitalized data companies could theoretically build an industrial factory network. What would it cost a competitor to replicate your current factory network, and what is your plan to maintain the lead as the market becomes more attractive?

6. How do you think about dataset exclusivity vs. non-exclusivity? Are any of your major contracts exclusive to a single frontier lab, and how does that affect your ability to monetize the same factory footage across multiple customers?

7. Zhichu's MIT PhD research was in robotics automation for materials research. Will's experience at Greyscale AI involved computer vision for precision applications. How does the team's robotics technical depth translate into decisions about what data to collect and how to structure it for maximum training value?

8. The physical AI data wall is a problem that the largest tech companies in the world are acutely aware of. What is preventing Google, Meta, or Microsoft from building their own global factory data collection network rather than buying from you?

9. You raised a $6M seed led by Race Capital. What are the specific milestones that $6M funds, and at what point do you expect to raise a Series A -- is it factory network scale, revenue threshold, or something else?

10. Your two product lines -- egocentric plus exocentric footage with SOP annotations -- serve pre-training and fine-tuning respectively. Which customer need is generating the most revenue today, and how does the product mix evolve as models become more capable and data requirements shift from pre-training to specialized fine-tuning?
