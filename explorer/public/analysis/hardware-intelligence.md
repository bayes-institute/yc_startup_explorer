# Investment Memo: hardware intelligence (hi)

**YC Batch:** S26
**Stage:** Seed (2-person team, founded 2026)
**Location:** San Francisco, CA
**Tagline:** AI tools for the chips your AI runs on
**Website:** hardwareintelligence.ai

---

## 1. Industry Reality and Underlying Pain

The semiconductor industry sits at the center of the AI arms race, yet its design methodology has barely changed in two decades. Chip design -- the process of specifying, verifying, synthesizing, and taping out an integrated circuit -- is still dominated by legacy EDA (Electronic Design Automation) tools from Synopsys, Cadence, and Siemens EDA. These tools were architected in the 1980s and 1990s around scripting languages (Tcl, Perl), hardware description languages (VHDL, Verilog/SystemVerilog), and manual iteration loops that require teams of highly specialized engineers working for months or years on a single design.

The pain is structural and severe. A hyperscaler designing a custom AI accelerator (like Google TPU, AWS Trainium/Inferentia, or a startup-built ASIC) must navigate dozens of incompatible EDA tools, millions of lines of RTL code, labyrinthine verification flows, and physical design constraints that interact in non-obvious ways. Signoff -- the process of verifying that a chip will actually work when manufactured -- involves hundreds of discrete checks across timing, power, signal integrity, and manufacturability. Each design iteration that fails signoff can cost days of compute time and weeks of engineer time.

The talent bottleneck compounds the tooling problem. There are only tens of thousands of qualified chip design engineers worldwide, and demand from AI hardware startups, hyperscalers building custom silicon, and legacy chip companies has driven compensation to extraordinary levels. The result is a growing backlog: more companies want to build custom silicon than the industry has capacity to design it.

AI-generated code has begun transforming software engineering. The analogous transformation has not yet happened in chip design, despite the fact that the underlying artifacts -- RTL, constraint files, synthesis scripts, verification testbenches -- are all forms of structured text amenable to language model treatment. The bottleneck is not the concept; it is building tooling that understands chip design deeply enough to be genuinely useful rather than a toy.

---

## 2. Why This Problem Deserves a Company Now

Three forces have aligned to make an AI-native chip design toolchain viable and urgent now, specifically in 2025-2026:

First, the economics of custom silicon have become compelling for a broader population of companies. When AI inference costs dominate your P&L, the ROI on a custom ASIC shifts from speculative to clearly positive. Dozens of AI companies that previously ran on GPUs are now evaluating or actively pursuing custom silicon. This creates a customer base that did not exist five years ago.

Second, large language models have crossed a capability threshold in structured code generation. Models can now write syntactically valid and often semantically correct SystemVerilog, generate constraint files, interpret error messages from EDA tools, and reason about timing violations. The raw capability to assist with chip design exists; what is missing is the scaffolding -- agents that know the right sequence of tool invocations, the right way to interpret outputs, and the right way to iterate when something fails.

Third, the EDA incumbents are not positioned to lead this transition. Synopsys and Cadence have each acquired AI capabilities, but their business model depends on high per-seat license fees and proprietary tool lock-in. An open, agent-native interface that orchestrates across tools would commoditize their value proposition. They are structurally incentivized to integrate AI slowly and superficially.

The window for an agent-native toolchain is open now, before the incumbents consolidate their position around AI, and while the population of potential customers (AI hardware startups, custom silicon teams at hyperscalers, chip design services firms) is growing rapidly.

---

## 3. What Customers Did Before

Before hardware intelligence, teams attempting to accelerate chip design with AI cobbled together ad hoc solutions:

- Senior chip design engineers manually writing and iterating on RTL, with AI coding assistants (Copilot, Cursor) providing marginal help on boilerplate but unable to reason about chip-specific constraints.
- Internal scripts and proprietary flows at large companies (Google, Apple, Intel) that were never productized or shared.
- Academic tools like PyRTL, Chisel, or OpenROAD for open-source flows, which reduce cost but not the fundamental complexity of the design process.
- Offshore chip design services firms (in India, Taiwan) that provide lower-cost engineering labor but not faster turnaround or fewer errors.
- Point-solution AI tools addressing narrow sub-problems (e.g., ML-based floorplanning from Google DeepMind, EDA tool optimization) but not integrated into end-to-end flows.

The customer experience with these approaches was characterized by: slow iteration cycles (days per signoff run), high engineer cost, poor observability into where time was being spent, and brittle automations that broke when the design changed.

---

## 4. Product Mechanics

Based on public positioning, hardware intelligence is building an end-to-end, agent-native toolchain for chip design. The key product concept is that AI agents orchestrate the full chip design flow -- from RTL specification through synthesis, verification, place-and-route, and signoff -- rather than assisting with individual steps in isolation.

"Agent-native" implies the product is designed from the ground up around LLM agents as first-class participants in the workflow, not as a bolted-on assistant to an existing tool. This means:

- Agents that understand the semantic structure of chip design artifacts (RTL, SDC constraints, LEF/DEF physical files, DRC/LVS runsets).
- Agents that can invoke EDA tools, parse their outputs, diagnose errors, and iterate autonomously.
- A control layer that tracks state across the design flow and maintains context about the designer intent, enabling agents to make appropriate decisions at each step.
- Human-in-the-loop checkpoints for decisions requiring judgment, combined with autonomous execution for well-defined sub-tasks.

The specific mechanisms of the product (which EDA tools are integrated, how verification is handled, whether the company provides compute or integrates with existing EDA licenses) are not publicly detailed, which is appropriate for an S26 company.

---

## 5. Key Wedge and Differentiation

The founding team technical differentiation is exceptional for a 2-person pre-seed company:

**Athreya Anand (CEO):** Chip design experience at Google (AI efforts), AWS Inferentia (silicon-level AI accelerator), and Tesla. Also has ML/AI expertise from Georgia Tech and led agentic workflow tools. This is rare -- most AI engineers have never worked on actual silicon, and most chip engineers have not built production AI systems.

**Rishov Sarkar (co-founder):** PhD in ECE from Georgia Tech with direct experience building simulators for AMD AI Engine accelerator and LLVM-based compilation flows at Siemens EDA. LLVM expertise is particularly relevant because modern chip design increasingly involves compilation toolchains for configurable accelerators.

The wedge is credibility and domain depth. Building AI tools for chip design is technically demanding in a way that most software startups are not. EDA tools have steep learning curves, idiosyncratic interfaces, and outputs that require expert interpretation. A team without real chip design experience would build tools that seem useful in demos but fail on real tapeouts. This team has the background to build something that works on real designs.

A secondary differentiator is timing -- S26 means they are building during the peak of demand for AI hardware, with the fastest-growing pool of potential customers in the industry history.

---

## 6. Customer Profile

**Primary:** AI hardware startups building custom ASICs or chiplets. These companies are well-funded, have urgent time-to-market pressure, and often lack the bench depth of an established chip company. They are the customers most likely to try a new toolchain because the status quo does not serve them well.

**Secondary:** Custom silicon teams at hyperscalers (Google, AWS, Microsoft, Meta) building AI accelerators. These teams have massive internal tooling but are under pressure to reduce design cycle time. They are harder to sell to (procurement complexity, NIH culture) but represent enormous contract value.

**Tertiary:** Chip design services companies and fabless companies doing periodic ASIC designs who need to extend their engineering capacity without proportional headcount growth.

**Early adopters likely share:** urgency (tape-out deadlines), willingness to experiment (they are building new products anyway), and some internal AI engineering capability to work with an early-stage product.

---

## 7. Business Model and Pricing

Specific pricing is not public. Likely models include:

- **SaaS subscription** tied to number of active chip design projects, number of engineer seats, or compute consumed by agents.
- **Usage-based pricing** on EDA tool invocations or agent compute hours, which aligns cost with value delivered.
- **Enterprise contracts** for hyperscaler and large chip company customers, structured around annual commitments.

The natural price point is high -- EDA licenses from Synopsys and Cadence cost hundreds of thousands to millions of dollars per year per designer, and chip design engineers cost $250,000-$500,000+ fully loaded annually. Even a tool that saves 20% of engineer time delivers enormous ROI at almost any price point under $100,000 per seat per year.

The challenge is that EDA procurement decisions at large companies are controlled by CAD teams who are relationship-bound to incumbents and resistant to new tools entering the flow. Startups and mid-tier chip companies are the path of least resistance.

---

## 8. Competitive Landscape

**EDA incumbents with AI additions:**
- Synopsys DSO.ai -- applies ML to physical design optimization. Point solution, not an end-to-end agent flow.
- Cadence AI-driven EDA -- similar positioning, focused on specific optimization steps.
- Siemens EDA (Mentor) -- acquired AI capabilities, but culturally and structurally conservative.

**Startups:**
- Copilot for chip design attempts (various academic spinouts) -- typically focus on RTL generation only, not full-flow.
- No well-funded direct competitor with an end-to-end agent-native positioning has publicly emerged as of S26.

**Open source:**
- OpenROAD and related open-source EDA tools lower barriers but do not provide AI orchestration.

**Internal tools at hyperscalers:**
- Google, Apple, and others have invested in ML for chip design internally (e.g., AlphaChip for floorplanning). These are not productized and create a build-vs-buy dynamic for the company.

The key competitive question is whether the EDA incumbents can move fast enough to ship a genuinely agent-native toolchain before hardware intelligence establishes customer relationships and product-market fit. The incumbents structural incentives suggest they cannot -- but they have distribution advantages that cannot be ignored.

---

## 9. Expansion Path

**Near-term (0-18 months):** Establish product-market fit with 3-5 AI hardware startups doing active chip designs. Demonstrate measurable reduction in design cycle time or engineer hours on real tapeouts. Build pipeline to hyperscaler custom silicon teams.

**Medium-term (18-36 months):** Expand to full-flow coverage across ASIC and FPGA design. Build integrations with major EDA tool suites (Synopsys, Cadence, Siemens) to position as the orchestration layer on top of existing tool investments rather than a replacement. Hire chip design engineers and AI engineers to expand product breadth.

**Long-term:** Platform play -- hardware intelligence becomes the standard interface through which chip designs are created, regardless of the underlying EDA tools. Potential to capture data network effects as more designs run through the platform, improving agent performance. Possible upmarket move to support automotive, aerospace, and defense chip design, where regulatory requirements and complexity are even higher.

A secondary expansion vector is the IP library and reuse angle -- the platform could help teams identify and adapt existing design IP rather than building from scratch, further compressing design time.

---

## 10. What Is Missing from Public Data

- **Customer traction:** No public information on whether hardware intelligence has paying customers, design pilots, or LOIs. For an S26 company this is expected, but it is the most critical unknown.
- **Product specifics:** The "end-to-end toolchain" claim is ambitious. No public detail on which parts of the design flow are implemented vs. roadmapped, which EDA tools are integrated, or what the actual user interface looks like.
- **Verification approach:** Chip design verification (functional correctness, formal methods, simulation) is arguably the hardest and most time-consuming part of chip design. No indication of how the product handles this.
- **Compute and infrastructure:** Running EDA tools at scale requires significant compute infrastructure. No detail on whether hardware intelligence provides this or integrates with customer-owned licenses and compute.
- **GTM strategy:** No detail on how the company plans to reach its first customers -- direct sales, community, conference presence at DAC (Design Automation Conference) or ISSCC, etc.
- **IP and proprietary data:** Chip design is a domain where proprietary training data could provide a meaningful moat. No detail on whether the company has access to real design datasets.

---

## 11. Founder Interview Questions

1. Walk me through a specific chip design task that your tool can complete autonomously today -- from prompt to verified RTL or from RTL to signed-off netlist. Where exactly does the agent hand off to a human, and why?

2. Your product is described as "end-to-end." Which stages of the design flow are fully implemented, which are partially implemented, and which are on the roadmap? What is the hardest remaining stage to automate, and how do you plan to approach it?

3. Chip design verification (simulation, formal verification, DV) is often 60-70% of the engineering effort on a modern design. How does your toolchain approach verification -- does it generate testbenches, run simulators, interpret coverage reports, or all of the above?

4. EDA tool integration is notoriously difficult -- each tool has idiosyncratic scripting interfaces, output formats, and error modes. How do you handle this technically, and how many EDA tools are you integrated with today?

5. Do you have any paying customers or active design pilots? If yes, what is the design -- ASIC, FPGA, which process node -- and what measurable result have you demonstrated so far?

6. The incumbents (Synopsys, Cadence) are also investing in AI. What specifically would prevent them from shipping a comparable agent-native flow within 18-24 months, and what is your durable advantage if they do?

7. Training data is critical for AI systems that reason about chip design. What proprietary data do you have access to, or how do you plan to acquire it? Are there legal or IP concerns from training on customer design data?

8. Your customer base likely includes AI hardware startups and hyperscaler custom silicon teams. These have very different sales motions -- startup founders you can reach directly vs. hyperscaler procurement and CAD teams. Which are you targeting first and why, and what does your first sales interaction look like?

9. Chip design tools must be trustworthy -- an error that survives to tape-out can cost millions of dollars. How do you handle cases where the agent makes a mistake? What is your liability posture, and how do you build designer trust in the system?

10. The chip design engineer pool is small and expensive. Are you building a tool that makes existing chip engineers more productive, or a tool that eventually enables people without chip design expertise to design chips? These are different products with different GTM motions -- which is it, and why?
