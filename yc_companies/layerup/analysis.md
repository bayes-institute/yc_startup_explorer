# Layerup Investment Memo

**Batch:** S22 | **Stage:** Growth | **Team:** 11 | **Location:** San Francisco, CA
**Tagline:** Agentic AI OS for Financial Services and Insurance
**Website:** https://www.uselayerup.com/

---

## 1. Industry Reality and Underlying Pain

Insurance and financial services are the most paper-heavy, labor-intensive white-collar industries in the global economy. A property and casualty claims workflow requires a human adjuster to intake a first notice of loss, pull policy documents, order an inspection, receive the inspector's report, calculate coverage, negotiate settlement, issue payment, and close the file: a process spanning 15–45 days involving 8–15 distinct system interactions and hundreds of document touchpoints per claim.

The structural problem is threefold:

**Workforce economics:** Insurance adjusters, underwriters, and loan processors are expensive, in short supply, and handle high-volume repetitive work. The average property claims adjuster handles 80–150 files simultaneously. Catastrophe events (hurricanes, wildfires, earthquakes) spike claim volume by 10–20x overnight, and a carrier cannot hire and train adjusters in that timeframe.

**System fragmentation:** Large carriers run 5–15 distinct core systems (policy administration, claims management, document management, billing, actuarial, fraud detection, external data APIs). None of these were designed to talk to each other, and the integration layer is decades-old middleware or manual copy-paste workflows.

**Process opacity:** Business leaders in insurance measure cycle time and loss adjustment expense (LAE), but the actual work happening inside the workflow is invisible. AI copilots that surface recommendations do not solve the throughput problem: they just add another interface to the stack.

---

## 2. Why This Problem Deserves a Company Now

**Agentic AI has crossed the capability threshold.** The prior generation of insurance automation (RPA, BPM platforms like Pega and Appian) required deterministic rule definition for every edge case. Large language models with tool-calling capabilities can now navigate ambiguous instructions, interpret unstructured documents, handle exception cases, and operate across systems without requiring pre-programmed decision trees.

**The talent shortage is acute and structural.** The U.S. property and casualty industry alone has approximately 300,000 claims professionals, most of whom are aging out. Automation is not a nice-to-have: it is a workforce continuity imperative.

**Long-horizon agents are now viable.** Current agent architectures can execute multi-step workflows uninterrupted for hours or days with sufficient reliability for production use in insurance workflows, where the stakes are high but the decisions are rule-bound enough to be delegable.

---

## 3. What Customers Did Before

Before Layerup, insurance and financial services teams attempted workflow automation through:

- **RPA (UiPath, Automation Anywhere, Blue Prism):** Scripted bots that replicate mouse clicks and screen reading. Brittle, require constant maintenance when UIs change, cannot handle unstructured documents, and cannot reason through exceptions.
- **BPM/BPA platforms (Pega, Appian, Guidewire):** Workflow orchestration with rules-based automation. Require massive implementation projects (18–36 months, $5M–$50M for large carriers) and produce workflows that are still human-centric.
- **Point AI solutions (Tractable, Cape Analytics, Shift Technology):** Vertical-specific AI that solves one sub-problem but does not automate the end-to-end file. Requires integration with existing workflows.
- **Offshore BPO:** Low-cost labor in India, Philippines, and Eastern Europe handling document processing and data entry. Compresses cost but not cycle time.
- **Copilots and AI assistants:** Help individual adjusters work faster but do not remove humans from the loop or reduce headcount.

None of these approaches offer end-to-end autonomous execution. Layerup's bet is that the combination of LLM reasoning, tool-calling, and system integration can do what no prior technology could: run an insurance workflow from intake to closure without human handoffs.

---

## 4. Product Mechanics

Layerup is described as an Agentic AI Operating System for insurance and financial services. Based on available information:

**Core architecture:**
- **System integration layer:** Agents connect to existing carrier systems (claims management, policy administration, document management, external data APIs) without requiring rip-and-replace.
- **Long-horizon agent execution:** Agents run uninterrupted for hours or days, executing multi-step workflows (intake, document review, coverage verification, payment initiation) end to end. Not a copilot that assists; autonomous execution with defined approval gates.
- **Governance and visibility layer:** Audit logs, reasoning traces, approval controls, and exception handling. Required for enterprise adoption in regulated industries.
- **Elastic scaling:** Agent capacity scales on demand, critical for catastrophe events where claim volume spikes 10–20x overnight.

**Workflow coverage:** Claims (auto, property, specialty), underwriting, lending, collections, payments, fraud detection, compliance.

**KPI alignment:** Layerup explicitly positions against cycle time, claim closure time, file readiness, files per FTE, and loss adjustment expense: the metrics insurance executives manage. This is a sophisticated GTM choice.

---

## 5. Key Wedge and Differentiation

**End-to-end execution, not copilot.** The dominant frame in enterprise AI is the copilot. Layerup explicitly rejects this: "Not a chatbot. Not a copilot. Autonomous operations." This positioning bet requires genuinely reliable autonomous execution to sustain.

**Works inside existing systems.** The no-rip-and-replace deployment model is critical for enterprise adoption. A carrier's core systems (Guidewire, Duck Creek, Majesco) represent decades of configuration and data. Any product that requires replacing them faces a 5–10 year sales cycle.

**Industry-specific governance.** Generic AI platforms (Microsoft Copilot, Salesforce Einstein) do not have insurance-specific approval workflows, regulatory compliance framing, or audit log structures calibrated for claims decisions.

**Elastic labor model.** The framing of AI agents as elastic labor maps directly to how insurance CFOs think about loss adjustment expense and operational leverage.

---

## 6. Customer Profile

**Primary buyers:** Chief Claims Officers, Chief Underwriting Officers, Chief Operating Officers at:
- Large P&C carriers (Travelers, Nationwide, Progressive, Chubb): largest deal size, longest sales cycle
- Mid-size specialty insurers and regional carriers: faster decisions, high willingness to experiment
- MGAs (managing general agents): often more tech-forward, good reference customers
- Mortgage servicers, lending institutions, collections operations in financial services

**Economic buyer:** C-suite or VP-level operations executive who owns LAE or operational cost targets.
**Technical buyer:** Chief Technology Officer or Chief Data Officer who must approve system integration and security.
**Champion:** Claims transformation leaders or digital innovation officers who have budget for AI experiments.

**Sales motion:** Enterprise, relationship-driven. The "Fortune 500 Carriers" reference suggests at least some large anchor customers. Deal sizes likely in the $500K–$5M+ annual range.

---

## 7. Business Model and Pricing

No public pricing available. Based on the enterprise positioning and comparable workflow automation platforms:

- **Outcome-based pricing:** A portion of the LAE reduction delivered by agents. High upside for both parties, requires sophisticated measurement baseline.
- **Per-agent or per-workflow subscription:** Annual contract covering a defined number of concurrent agents or workflow executions per year.
- **Implementation plus SaaS hybrid:** A professional services implementation fee plus an annual SaaS fee for ongoing access.

**Revenue context:** Layerup has been active since 2022 (S22 batch) and has grown to a team of 11, suggesting meaningful revenue traction without disclosed metrics. The pivot from Coinbooks (Web3 DAO accounting, raised $3.2M in early 2022) to enterprise AI for insurance indicates a significant product evolution.

---

## 8. Competitive Landscape

**Enterprise AI automation for insurance:**

- **Gradient AI:** ML-based underwriting and claims severity prediction. Predictive analytics layer, not end-to-end workflow automation. Raised $56M.
- **Palantir AIP for Insurance:** Enterprise AI platform with insurance verticals. Enormous brand and resources. High implementation complexity.
- **Microsoft Copilot for Insurance:** Copilot embedded in existing Microsoft tools. Assist, not autonomous execution. Leverages existing enterprise relationships.
- **Appian / Pega (with AI features):** BPM incumbents adding AI capabilities. Deep existing relationships with carriers but legacy architecture limitations.
- **Insurtech AI startups (Tractable, Cape Analytics, Shift Technology):** Point solutions for specific sub-problems. Potential partners rather than direct competitors.

**The competitive gap:** No well-capitalized competitor currently offers genuinely autonomous, end-to-end claims or underwriting workflow execution that operates inside existing carrier systems without major replacement. Layerup's window is the period before Microsoft, Salesforce, or a major consulting firm builds or acquires this capability specifically for insurance.

---

## 9. Expansion Path

**Phase 1 (Current):** Land with initial enterprise carrier customers on specific workflow automation. Prove cycle time reduction and LAE impact with measurable KPIs.

**Phase 2:** Expand within the customer. Land in auto claims, expand to property, specialty, commercial lines. Land in claims, expand to underwriting, then collections and compliance.

**Phase 3:** New customer acquisition via case studies and executive references. Insurance is a relationship industry: a proven case study at a Tier 1 carrier opens doors across the industry.

**Phase 4:** Financial services expansion. The same agentic workflow orchestration applies to mortgage servicing, auto lending collections, commercial banking compliance, and trade processing.

**Phase 5:** Platform play: third-party agent marketplace where insurance-specific agents (fraud detection agent, reserve adequacy agent, regulatory compliance agent) can be deployed on the Layerup infrastructure.

**Data moat:** As Layerup's agents execute millions of claims and underwriting workflows, they accumulate proprietary operational data on which edge cases arise, which decision paths are most common, and which document types create exceptions. This data fine-tunes models in ways a new entrant cannot replicate.

---

## 10. What Is Missing from Public Data

- **Revenue and customer count:** No disclosed MRR, ARR, or named enterprise customers. The Fortune 500 carrier claim is unverified.
- **Pivot history clarity:** Layerup originated as Coinbooks (Web3 DAO accounting) in early 2022, raised $3.2M, and pivoted to enterprise AI. The depth of domain expertise in insurance relative to the original pivot is an open question.
- **Agent reliability and error rates:** Autonomous execution in insurance carries real legal and financial stakes if an agent incorrectly denies a claim or issues an erroneous payment.
- **Regulatory validation:** Specific regulators that have reviewed or approved the autonomous claims processing model are not disclosed.
- **Technical differentiation vs. general agentic frameworks:** How Layerup's agent infrastructure differs from building on top of OpenAI function calling or LangGraph is not clear from public information.
- **Competitive moat against Palantir/Microsoft:** The competitive response from well-resourced incumbents with existing carrier relationships is the most material risk.

---

## 11. Founder Interview Questions

1. Layerup started as Coinbooks, a Web3 accounting platform for DAOs. Walk me through the full journey from that origin to being trusted by Fortune 500 insurance carriers, and what specifically in that pivot gave you conviction that autonomous agents for insurance was the right bet?

2. Autonomous operations is the central product claim. What is your current human-in-the-loop rate on production workflows, which decision types always require human approval, and what is the agent error rate on completed tasks?

3. Carrier core systems (Guidewire, Duck Creek, Majesco) are notoriously difficult to integrate with. How do your agents connect to these systems (via official API, RPA-style UI interaction, or custom middleware), and how does that affect brittleness and maintenance burden?

4. You mention Fortune 500 carriers as customers. Can you share how many live production deployments you have, what workflows are in production, and what measurable LAE or cycle time improvement those customers have confirmed?

5. Regulatory scrutiny of automated claims decisions is increasing. How do you handle the scenario where an agent makes an incorrect coverage determination: who is liable, how does the carrier explain the decision to a policyholder, and have you engaged state insurance regulators directly?

6. Microsoft Copilot, Salesforce, and Palantir all have enterprise insurance initiatives with far larger sales forces and existing carrier relationships. What specifically prevents them from building what you have built within 18 months?

7. What is your go-to-market motion: are you selling through insurance consulting firms (Accenture, Deloitte, EY), directly to carrier C-suites, or through system integrators, and what has been the most effective channel so far?

8. Given the catastrophe event use case you highlight, have you actually been stress-tested by a real CAT event where a carrier needed to process 10–20x normal claim volume, and if so, what happened?

9. What does a full Layerup deployment cost a carrier in implementation fees, and what is the typical time from contract signature to production agents handling live claims?

10. If you win the insurance vertical over the next 5 years, what does the adjacency expansion look like: do you go deeper into insurance (life and health) or broader into financial services, and which direction represents the larger market opportunity?
