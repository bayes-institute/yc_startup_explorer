# Investment Memo: Maya Labs

**Batch:** YC S22
**Stage:** Seed / Early
**Category:** Artificial Intelligence, Generative AI, Robotic Process Automation, B2B
**Location:** Bengaluru, India
**Team Size:** 5
**Founded:** 2020

---

## 1. Industry Reality and Underlying Pain

The core pain Maya Labs is attacking is deceptively simple to state: software automation is too hard and too brittle. Despite decades of automation tooling -- from early ETL pipelines to Zapier-style no-code integrations to RPA bots -- the vast majority of knowledge work processes that could theoretically be automated still require human execution. The gap is not for lack of demand; it is for lack of tractable tools.

Traditional RPA from vendors like UiPath and Automation Anywhere requires specialist operators to build and maintain brittle rule-based workflows that break when UIs change. No-code tools like Zapier are powerful for simple, pre-integrated workflows but fail for complex multi-step processes, conditional logic, or tasks requiring external knowledge. Custom scripting in Python is expressive but requires developers and creates ongoing maintenance burden.

The deeper research problem Maya Labs is addressing is program induction: the ability for a machine to infer the correct program to solve a task from natural language descriptions or demonstrations, rather than requiring explicit coding. If solved at a general level, it would compress the time-to-automate for any complex task from hours or days to seconds, unlocking enormous productivity value across all knowledge work.

---

## 2. Why This Problem Deserves a Company Now

Maya Labs was founded in 2020, before the current wave of large language models made program synthesis and natural language-to-code significantly more tractable. The founders took a distinctive approach: developing their own theoretical framework (the g-index for measuring generalization ability) and a custom flow-based programming language (MayaLang) as a structured representation for programs that machines could learn to generate.

The timing argument is two-layered. The long-term bet is that reaching general program induction represents the most transformative possible outcome in software. The short-term product (PAC-1, the natural language scripting system released in 2023) is a real product that solves real automation use cases today, while the company continues the harder research track.

The emergence of GPT-3 and subsequent models has both validated and complicated Maya Labs' position. It validated the thesis that natural language is a tractable interface for programming. It complicated the competitive landscape by making many narrow applications of NL-to-code achievable with off-the-shelf models. The Maya Labs differentiator is the interpretable, flow-based program representation that allows continuous learning from demonstrations, a capability that pure LLM-based code generation lacks.

---

## 3. What Customers Did Before

Before Maya Labs, users solving multi-step automation problems turned to:

Zapier and Make for connecting SaaS applications via pre-built integrations. Powerful for simple trigger-action workflows between supported apps, but not designed for complex conditional logic, custom scraping, or tasks requiring external context.

UiPath and Automation Anywhere for enterprise RPA. Capable but expensive, brittle to UI changes, and requiring certified specialist operators to build and maintain.

Custom Python and Node.js scripting by developers. Flexible but requires technical resources, takes significant time to build, and creates ongoing maintenance burden.

Node-RED and similar flow-based programming tools for IoT and data pipeline automation. Closer to Maya Labs' approach but requiring technical users to manually build graphs with no natural language interface or machine learning to generate programs.

Freelance automation specialists or offshore development teams. High cost, slow turnaround, and creates dependency on external vendors.

---

## 4. Product Mechanics

Maya Labs has built two interrelated systems.

The foundational layer is MayaOS -- a fork of the Node-RED flow-based programming engine -- which represents programs as directed acyclic graphs of reusable components (nodes) connected by wires (edges). This representation is human-interpretable (you can visualize the execution), machine-learnable (programs are structured graphs, not arbitrary code), and composable (complex programs are built by combining simpler components).

The product layer is PAC-1 (Plastic Auto-Constructor), the natural language scripting engine that converts English-language step-by-step instructions into executable MayaLang programs. PAC-1 is not a pure LLM wrapper; it is a specialized interpreter that converts natural language steps into the flow-based program graph, using code generation models for custom function synthesis and the flow-based representation for structural composition.

Users write programs in a numbered, English-language step format with conditional logic, loops, branching, variables, and references to external data sources. PAC-1 converts these to deployable programs. The Maya editor provides a visual flow diagram to inspect and debug what the program is doing. Workers (program instances) can be spawned, directed, and coordinated via PAC-1's API, enabling multi-agent orchestration for complex business processes.

The system can be extended through programming by demonstration: showing PAC-1 two or three examples of new program behaviors allows it to generalize to unseen but similar commands without retraining the base model.

---

## 5. Key Wedge and Differentiation

Interpretable program representation: The flow-based graph representation makes Maya programs inspectable, debuggable, and modifiable by non-programmers. This is a significant advantage over LLM-generated code, which is a black box that breaks unpredictably.

Few-shot learning from demonstrations: The ability to teach PAC-1 new skills by showing two or three examples without fine-tuning the entire model is a form of in-context generalization that goes beyond what prompt engineering alone achieves. This plasticity is the distinctive technical claim of the Maya Labs research program.

The g-index as a research framework: Maya Labs has developed a formal benchmark for measuring generalization ability in program induction systems. This gives the team a precise way to measure and improve the system's ability to generalize to unseen tasks, which is the core problem that separates narrow automation tools from genuinely general-purpose systems.

Long-horizon process automation: PAC-1's ability to handle multi-step, branching, long business processes including spawning sub-workers and coordinating multiple agents in parallel goes beyond what simple LLM chatbots or Zapier-style tools can achieve.

---

## 6. Customer Profile

Maya Labs' natural customer profile is a technically literate non-programmer: a data analyst, operations manager, or business developer who understands what they want a process to do but cannot build it in traditional code. This user profile is enormous and underserved.

In the B2B context, target buyers are operations leads at small-to-mid-size companies running complex multi-system workflows that outstrip what Zapier can handle but do not justify the cost of a developer or an RPA specialist. Examples include agencies building client research automation, finance teams building data ETL pipelines between disparate sources, and sales teams building outbound workflows combining web scraping, AI generation, and CRM updates.

The Indian market is a natural first market given the Bengaluru base: a large population of technically literate professionals, a high density of software services companies running complex internal processes, and cost sensitivity that makes manual process execution expensive relative to automation.

---

## 7. Business Model and Pricing

Maya Labs' pricing model is not disclosed in public materials. Given the platform nature of the product, likely model options include:

A usage-based model where customers pay per workflow execution or per compute hour consumed by running Workers.

A seat-based SaaS model where individual users or teams pay a monthly fee for access to the PAC-1 platform and MayaOS runtime.

A hybrid model with a free tier for limited usage and paid tiers for production workloads, matching the developer-tool acquisition motion implied by the Python SDK and CLI.

The open-source positioning of MayaOS (a fork of Node-RED) combined with a commercial product layer is a defensible go-to-market: the open-source layer drives adoption and community, the commercial layer monetizes production usage.

---

## 8. Competitive Landscape

General LLM coding tools such as GitHub Copilot, Cursor, and Claude generate code for developers, not programs for non-programmers. They compete on developer productivity, not on no-code automation.

No-code automation platforms such as Zapier, Make, and n8n have strong network effects through pre-built integrations with popular SaaS apps, but are limited in expressiveness for complex logic. Natural language interfaces are being added to these platforms, representing a meaningful competitive threat.

RPA platforms such as UiPath, Automation Anywhere, and Microsoft Power Automate are enterprise-grade but expensive, complex, and brittle. The shift toward AI-native automation is beginning within these platforms, and they have the enterprise distribution advantages that Maya Labs lacks.

AI agent platforms such as LangChain, CrewAI, Autogen, and Relevance AI represent the most direct competitive threat to Maya Labs' multi-worker orchestration capability. The key differentiation is Maya Labs' emphasis on interpretability and plasticity from demonstrations versus pure LLM orchestration.

---

## 9. Expansion Path

Near-term: Focus PAC-1 on specific high-value verticals where complex multi-step automation is well-understood -- sales automation, data ETL, research workflows. Build repeatable deployment templates that reduce time-to-value for new customers.

Medium-term: Move from Level 1 generalization (within known task domains) to Level 2 generalization (across task domains). Level 2 capability would allow a user to combine previously separate skill programs in novel ways without showing demonstrations.

Long-term: The research vision is Level 3 generalization -- a system that can adapt skills from one domain to a completely novel domain without human intervention. This would represent a step-change in the value of the platform.

Geographic expansion: India is the natural first market. Southeast Asia and Middle East markets with high concentrations of knowledge workers and cost sensitivity are adjacent.

---

## 10. What Is Missing from Public Data

Commercial traction: There is no public disclosure of customer count, revenue, or growth trajectory. Given the YC S22 batch and the small team of 5 people in 2026, the commercial scale of the business is unclear.

PAC-1 adoption metrics: How many users have deployed PAC-1 programs in production? What is the breadth of task types being automated? What does retention look like?

Competitive positioning relative to LLM agent platforms: The agent orchestration space has evolved rapidly since PAC-1 was released in 2023. How Maya Labs' interpretable flow-based approach competes with platforms like CrewAI and LangGraph is unclear.

Fundraising status: Investors listed include First Cheque and India Quotient (Indian early-stage VCs) and YC. The current funding level relative to the research ambition is a key question.

Team technical depth: A 5-person team pursuing both a commercial product and fundamental AI research simultaneously is stretched. Who are the non-founding team members and what are their roles?

---

## 11. Founder Interview Questions

1. PAC-1 was released in March 2023 -- how many production deployments are running today, what is the breadth of use cases, and what does retention look like for customers who build automation workflows with the platform?

2. The agent orchestration space has exploded since PAC-1 launched -- how do you position Maya Labs against platforms like CrewAI, LangGraph, and Autogen that also enable multi-agent orchestration using LLMs, and what does a user get with Maya that they cannot replicate with those tools plus GPT-4?

3. The flow-based program representation is your core technical bet for interpretability and learning -- how does a non-technical user interact with the visual flow editor in practice, and at what complexity level does the representation become harder to understand than just reading the natural language script?

4. Your g-index benchmark is a formal framework for measuring generalization -- where does PAC-1 currently sit on the Level 1 to Level 3 spectrum, and what specific capability improvements are required to reach Level 2 generalization?

5. The research mission of building self-programming machines and the near-term business of selling automation software could diverge significantly in resource allocation -- how do you think about the tension between building revenue to sustain the team and staying on the research path toward general program induction?

6. Programming by demonstration -- teaching the system new skills from 2-3 examples -- is a distinctive claim. Can you walk through a concrete example of this working in production: what task, how many demonstrations were needed, and how reliably did it generalize to unseen commands of the same type?

7. With a 5-person team based in Bengaluru, what is your go-to-market motion -- are you selling primarily inbound, outbound, or through community and open-source adoption -- and what does the typical customer acquisition journey look like today?

8. Node-RED (which MayaOS forks) has its own active community and commercial ecosystem -- how do you differentiate Maya Workers from simply using Node-RED directly, and is there any risk that the Node-RED community or commercial vendors build directly competing natural language interfaces?

9. What is your current monthly burn, runway, and the specific milestone you are targeting before raising a next round -- and what does the evidence need to look like to make the thesis legible to a US or European institutional investor?

10. If you could only solve one specific automation use case with PAC-1 deeply enough to own it in the market -- the way Calendly owns meeting scheduling or Stripe owns payment integration -- what would that use case be, and why haven't you made that bet explicitly yet?
