# Atrisa — VC Analyst Investment Memo

**YC Batch:** P26 | **Location:** San Francisco, CA | **Category:** AI / Semiconductor Design / EDA / Analog Circuits
**Team:** 3 | **Founded:** 2026 | **Website:** https://atrisa.ai
**Data Confidence:** Medium — website was well-crawled with substantive product positioning; the company is very early stage with no disclosed customer metrics or technical benchmarks

---

## Industry Reality and Underlying Pain

Analog circuit design occupies a peculiar position in the semiconductor industry: it is simultaneously one of the most critical functions in electronics and one of the least automated. While digital chip design has been dramatically transformed by EDA tools (VHDL and Verilog for behavioral description, synthesis tools for logic optimization, automated place-and-route for layout), analog circuit design remains a largely manual, expert-driven craft. An analog design engineer sits at a simulator, runs SPICE simulations, interprets the results, makes intuitive adjustments based on deep domain expertise, runs more simulations, and iterates — a process that can take weeks or months for a single circuit block.

The economics of this are severe. A skilled analog IC designer in the US commands compensation packages of $250,000-$500,000 annually. They are among the scarcest technical resources in the semiconductor industry — university programs graduate far more digital designers than analog, and the skills are developed over years of mentored practice. The consequence is that analog design is a bottleneck in virtually every semiconductor company that builds mixed-signal chips (which is most of them — every chip that interfaces with the physical world requires analog components: ADCs, DACs, PLLs, bandgaps, oscillators, LDOs).

The specific workflow pain is visible in what Atrisa's website shows. A typical analog design session involves switching between schematic capture (setting up the circuit), SPICE simulation (running the analysis), waveform viewer (interpreting results), and the designer's own mental model of what to adjust. Each simulation run can take minutes for complex circuits. Repeated setup, tool switching, and manual handoffs between tasks consume a large fraction of the engineer's time — time that could be spent on the higher-level design judgment that humans genuinely add value on. The Atrisa website explicitly identifies "repeated setup, tool switching, and manual handoffs" as the core pain it addresses.

## Why This Problem Deserves a Company Now

The AI moment for analog design is arriving for two reasons. First, the generative AI capability to write, modify, and verify code — demonstrated at scale in software contexts — is beginning to be applied to the domain-specific languages and simulation scripts of EDA tools. An AI agent that understands SPICE syntax, knows the behavioral characteristics of transistor models, and can reason about circuit topology can do genuinely useful work on the repetitive, formulaic parts of analog design.

Second, the semiconductor industry is under significant talent pressure. Post-CHIPS Act investment in US domestic chip manufacturing has dramatically increased demand for semiconductor engineers at the same time that AI chip design (custom silicon for AI inference) is consuming large portions of the available talent pool. This creates urgency for tools that allow a smaller number of analog engineers to accomplish more — the "one engineer, ten times the leverage" framing on Atrisa's website is precisely this value proposition.

The founding team's timing is also deliberate: all three founders come from semiconductor industry backgrounds (KLA Semiconductors for AI research, Texas Instruments for engineering, and IIT Madras electrical engineering) and are building the tool they would have wanted as practitioners.

## What Customers Did Before

Analog design teams before Atrisa used one of two major EDA tool suites: Cadence Virtuoso (dominant in professional analog IC design, extremely expensive at $50,000-$200,000 per seat per year for full suites) or Synopsys HSPICE/Custom Compiler (the main alternative). Some teams use free alternatives like ngSPICE or LTspice for prototyping. All of these tools share the same fundamental workflow: manual schematic entry, manual simulation setup, manual result interpretation.

Some companies have attempted to automate parts of the analog design flow. Academic research in automated analog sizing (using machine learning to optimize transistor dimensions given performance specifications) has produced papers but limited commercial deployment. The challenge is that analog design involves continuous optimization across a multi-dimensional specification space (gain, bandwidth, noise, power, area) with complex interdependencies — and the solution space is not well-defined enough for the deterministic automation that works well in digital design.

## Product Mechanics

Atrisa positions itself as an AI copilot that works alongside analog engineers, handling the repetitive design, simulation, and debugging work so engineers can focus on higher-level judgment. The website shows a demo interface where a design session is active — a circuit schematic is visible alongside what appears to be a simulation control panel, with Atrisa in the "DESIGN SESSION READY" state awaiting instructions.

The workflow described is: tell Atrisa what to build, change, or verify; Atrisa carries the work "from intent to verified result." This suggests the agent can take a natural language specification (or a modification request) and execute the corresponding SPICE simulation setup, run the simulation, interpret the results, and propose circuit adjustments — the loop that a human engineer currently does manually.

The website mentions a specific circuit visible in the demo: an OTA (Operational Transconductance Amplifier) design, which is a standard analog building block used in filters, ADCs, and other signal processing circuits. Showing this specific circuit type is meaningful — OTA design is a well-understood problem with established design methodologies, making it a credible initial demonstration of AI-assisted analog design.

The "turn hard-won knowledge into team-wide leverage" framing is a reference to a specific institutional problem: in analog design, the expertise of a senior engineer (accumulated over 20+ years of designing and debugging circuits) is notoriously difficult to transfer to junior engineers. Design reviews, documentation, and mentoring help but do not systematically capture the tacit knowledge. Atrisa's implication is that the AI agent can encode this expertise in a way that makes it accessible to any team member.

## Key Wedge and Differentiation

Atrisa's specific differentiation is applying AI agents to the workflow layer of analog design — not attempting to fully automate the design (an extremely hard problem) but rather automating the execution tasks (setting up simulations, running them, interpreting results, making targeted adjustments) while leaving the design judgment to the human engineer. This is an important distinction: full analog design automation has been attempted academically for decades with limited success because the problem is underdetermined. AI-assisted workflow automation — where the agent handles the tedious execution while the engineer maintains creative control — is a more tractable problem that delivers immediate value.

The team's domain expertise is the initial credibility: Sayan Mitra from KLA Semiconductors (AI research in semiconductor metrology), Atman Kar from Texas Instruments (analog engineering), and Rithik Jain with GTM focus. The combination of AI research expertise and analog engineering domain expertise in a 3-person team is unusual and specifically suited to this problem.

## Customer Profile

The primary customer is an analog IC design team at a semiconductor company. This could be a large IDM (Intel, Texas Instruments, Analog Devices, ON Semiconductor), a fabless design company (Qualcomm, MediaTek, Broadcom), an AI chip startup (a large and growing category), or a vertically integrated technology company with in-house silicon design (Apple, Tesla, Google, Amazon). The buyer is the Director of Analog Design or VP of Engineering. The user is the analog design engineer, who would use Atrisa daily as a tool augmentation.

The most motivated early adopters are likely smaller analog design teams at AI chip startups or systems companies building custom silicon — teams that cannot afford the full roster of senior analog engineers needed for their design schedule and are actively looking for leverage tools.

## Business Model and Pricing

Pricing is not publicly disclosed. The most logical model is a per-seat subscription, priced relative to the cost of existing EDA tool seats — potentially $10,000-$50,000 per seat per year for professional use, which is significantly cheaper than the senior engineer headcount it partially replaces. (Inference.) Enterprise contracts for large semiconductor companies would be negotiated directly, with volume pricing. The demo request model on the website suggests a sales-assisted motion rather than self-serve.

## Competitive Landscape

The primary competitors are the EDA incumbents themselves: Cadence and Synopsys are both investing in AI-assisted design features. Cadence's Virtuoso AI Assistant and Synopsys' AI-based analog tools are emerging, though as of early 2026 they remain limited in capability. Among startups, Agnisys focuses on verification automation for analog designs. Verific provides design parsers. EETIMES has covered several academic spin-offs attempting automated analog sizing.

Atrisa's specific positioning as a workflow-layer AI agent (rather than an automated synthesis tool) is differentiated from both the academic automated design approach and the incremental AI feature additions being made to incumbent tools. The risk is that Cadence or Synopsys — both with deep customer relationships and massive R&D budgets — rapidly develops comparable AI copilot functionality, which would significantly disadvantage a 3-person startup with no distribution advantage.

## Expansion Path

The natural expansion path is from analog circuit simulation assistance to full-flow mixed-signal design support — covering the interaction between the analog and digital components of a chip, which is a particularly complex design challenge. From there, expanding to layout automation (translating schematic-level design to physical layout while meeting matching and shielding constraints) would be a large step up in value and complexity. Geographic expansion is less relevant than technology stack expansion, as semiconductor companies are globally distributed but the tool purchasing decisions are made at the team/engineering level.

## What Is Missing from Public Data

The company was founded in 2026 and is at the very earliest stage. There are no disclosed customer pilots, no technical benchmarks (for example, demonstrating that Atrisa's simulation setup is meaningfully faster than manual workflow), and no revenue data. The team of 3 raises the question of how much engineering depth exists to build the EDA tool integrations needed — SPICE simulators have complex APIs, and Cadence Virtuoso integration in particular is technically demanding. The specific AI model or agent architecture used by Atrisa is not described publicly. It is also unclear whether the product integrates with existing EDA tools (Cadence, Synopsys) or requires a standalone simulation environment.

## Founder Interview Questions

1. Does Atrisa integrate into existing Cadence Virtuoso or Synopsys workflows as a plugin, or does it require a separate simulation environment — and how have analog design teams responded to the integration story?

2. The OTA design visible in the demo is a well-understood circuit type — what is the most complex circuit Atrisa has successfully assisted with, and what was the engineering feedback from the designer who used it?

3. Cadence has hundreds of millions in R&D budget and deep customer relationships — what is your go-to-market strategy for a 3-person startup selling into semiconductor companies that have existing Cadence contracts?

4. What is the specific task the AI agent handles best today — schematic generation, simulation setup, result interpretation, or design modification — and where does it still require significant human handholding?

5. Analog design expertise is one of the scarcest engineering skills in the industry — how did the founding team validate that the AI system generates correct and reliable circuit guidance rather than plausible-sounding but incorrect suggestions?

6. Your background at KLA Semiconductors involved AI research in semiconductor metrology — how does that specific domain experience translate to AI for circuit design, and what have you borrowed from the metrology context?

7. What EDA simulators does Atrisa currently support (SPICE, Spectre, ngSPICE, HSPICE), and what is the integration complexity for a new customer to get started?

8. The "team-wide leverage" framing implies that Atrisa captures and distributes senior engineer knowledge — what is the specific mechanism for this, and how do you prevent the AI from propagating bad design practices from the captured knowledge base?

9. Are you currently in any paid pilots with semiconductor companies, and if so, what measurable workflow improvement (time per design task, simulation iterations required) have you demonstrated?

10. The analog design automation space has a long history of academic research that did not commercialize — what specifically makes Atrisa different from the automated analog synthesis research of the 1990s-2010s that also promised to automate expert design tasks?
