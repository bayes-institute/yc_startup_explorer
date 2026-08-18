# Artifact — VC Analyst Investment Memo

**YC Batch:** W25 | **Location:** New York City, NY | **Category:** Hardware Engineering Software / ECAD / Defense Tech
**Team:** 3 | **Founded:** 2025 | **Website:** artifact.engineer
**Data Confidence:** Medium — detailed product website with specific features and customer segments described, $3.5M fundraise announced, founders have strong domain credentials; revenue and customer details not public

---

## Industry Reality and Underlying Pain

Hardware engineering — specifically the design of complex electrical systems, avionics, and interconnected multi-subsystem hardware — is one of the last domains of professional software that has not been meaningfully modernized in the past two decades. The tools that electrical engineers and systems architects use to design wiring harnesses, schematic systems, and complex avionics are largely the same category of tools that existed in the 1990s and early 2000s: MATLAB for analysis, legacy ECAD (Electrical Computer-Aided Design) tools like Altium or Cadence for circuit board design, and Microsoft Excel or Word for documenting system interdependencies, pin tables, and harness layouts. None of these tools were designed for collaborative, multi-team system-level electrical design, and none integrates design, procurement, manufacturing output generation, and verification in a single environment.

The problem is acute in aerospace and defense, where Artifact explicitly targets. An avionics system on a modern aircraft or spacecraft involves hundreds of thousands of wire connections, dozens of interdependent subsystems, and a multi-year design lifecycle across teams from different organizations that are often geographically distributed. The "tribal knowledge" problem is severe: experienced avionics engineers carry decades of institutional knowledge about which signals connect where, what the failure modes are, and why specific design decisions were made — knowledge that exists only in their heads or in undocumented Excel files. When those engineers leave, the knowledge walks out with them. The cost of this is enormous: Boeing's 737 MAX program, for example, suffered from exactly this kind of accumulated technical debt in how system interdependencies were understood and documented.

The manufacturing and procurement pain is equally real. When a harness design changes, the downstream artifacts — harness drawings, pin tables, BOMs (bills of materials) — must all be updated manually. In legacy workflows, this process is error-prone and slow. A design change that should take an hour propagates through the system over days or weeks as humans update spreadsheets and drawings manually. Design errors caught late in the manufacturing process can cost millions of dollars per incident in aerospace programs.

## Why This Problem Deserves a Company Now

Two forces make 2025 the right time for this product. First, the defense and commercial aerospace market is in a structural investment boom — SpaceX, Blue Origin, Hermeus, Joby, and dozens of other companies are building complex electrified and autonomous vehicles that require avionics and electrical system design at scales and complexities that strain existing tools. The talent supply of experienced avionics engineers has not kept pace with demand, making the multiplication of individual engineer productivity through better tooling a strategic priority rather than a convenience. Second, AI-assisted design tools (coding assistants, generative CAD, LLM-based documentation) have demonstrated enough capability that buyers now believe software can meaningfully assist in complex design tasks, lowering the activation energy for adopting a new AI-native tool category.

The founding team's timing is validated by their backgrounds: Antony Samuel was the Avionics Lead at Hermeus (Mach 5 aircraft), where he personally built and suffered with the inadequate tooling for avionics design at cutting-edge aerospace startups. Corbin Klett has an aerospace engineering PhD from Georgia Tech and embedded software background for high-speed aircraft. These are not people who read about the problem — they lived it, and they are building the tool they wish they had.

## What Customers Did Before

Hardware engineering teams designing complex electrical systems used a patchwork of inadequate tools that do not communicate with each other. System architects used MATLAB or SysML for high-level system modeling. Electrical designers used Altium, Cadence Allegro, or OrCAD for PCB-level design — tools that are not naturally suited for the harness and system-level wiring that characterizes avionics. Harness designers used specialized tools like CATIA Electrical (extremely expensive, complex) or Zuken E3 (legacy, difficult to configure), or more commonly fell back to 2D drawing tools like AutoCAD. BOMs were maintained in Excel. Documentation was maintained in Word. Pin tables were in Excel. Procurement was disconnected. There was no single source of truth that connected system architecture to component library to harness design to manufacturing output to verification status.

The result was what Artifact calls "tribal knowledge" — institutional understanding that lived in experienced engineers' heads rather than in a system. Collaboration was sequential rather than parallel: one team finished their design, passed it to the next team as a static file, and waited while that team worked before getting feedback on design conflicts or errors. Catching a wiring error required a physical build or a painfully manual review process.

## Product Mechanics

Artifact is a collaborative, version-controlled, multi-layered ECAD workspace designed specifically for complex electrical system design at the system level (as opposed to PCB-level, which is Altium and Cadence territory). The product allows teams to build a parts library (components with defined pinouts and metadata), draw system schematics connecting those components across subsystems, and view the design at multiple levels of fidelity using what they call "Design Blocks" and a "Navigation Map."

The key differentiating mechanics are automatic downstream artifact generation and real-time synchronization: when the system schematic changes, harness drawings, pin tables, and BOMs update automatically in real time. This eliminates the manual propagation step that is currently a major source of error and delay. Electrical rules checks (ERC) catch design errors programmatically before the system is physically built — analogous to how a compiler catches syntax errors before a program is run. Branch-and-merge version control (similar to Git for code) provides design history, the ability to try design variants without overwriting the main design, and frozen releases for manufacturing.

The product has ITAR and CUI compliant deployment options for aerospace and defense customers under NDA — a critical requirement for the primary customer segment. Bidirectional links to existing CAD systems allow Artifact to integrate into existing workflows rather than requiring wholesale replacement of all existing tooling.

## Key Wedge and Differentiation

The wedge is extreme domain specificity for aerospace and defense electrical system design. Existing ECAD tools (Altium, Cadence, CATIA Electrical, Zuken E3) are either PCB-focused (not system-level), prohibitively expensive (CATIA), legacy and difficult to configure (Zuken), or not designed for the multi-team collaborative workflow that characterizes modern aerospace programs. Artifact is explicitly positioning as the "system-level" design environment that sits above PCB design tools and integrates across the full engineering lifecycle: design, procurement, manufacturing, integration, test, and sustainment.

The ITAR-compliant deployment is a significant technical and regulatory moat — very few SaaS vendors have invested in the infrastructure and legal framework required to handle CUI (Controlled Unclassified Information) for defense programs. This is expensive and time-consuming to replicate and creates a natural barrier to commercial SaaS entrants who serve the defense market.

The founder credentials are the most compelling differentiator at this stage: Antony Samuel built avionics at Hermeus for the fastest aircraft ever built, and has direct personal experience with the exact workflow failures Artifact is solving. This gives the company a credibility advantage in enterprise defense sales cycles where buyers evaluate whether vendors truly understand their domain.

## Customer Profile

The primary buyer is the Head of Avionics, Lead Electrical Systems Engineer, or VP of Engineering at an aerospace and defense company — either a legacy prime contractor (Boeing, Lockheed, Northrop) or an emerging defense tech company (Hermeus, Joby, Anduril, Skydio). The evaluation process in aerospace is methodical and often relationship-driven: reference checks, security review, compliance documentation, and a technical pilot on a real (but not critical-path) program before broader adoption. The user base is electrical engineers and systems architects who are doing the day-to-day design work. The company specifically notes aerospace and defense organizations under NDA as current customers, suggesting enterprise deals are already in flight.

## Business Model and Pricing

Artifact almost certainly uses a seat-based SaaS model with enterprise pricing, given its focus on collaborative multi-user design and the enterprise-scale customers it targets (inferred). Pricing in enterprise engineering software typically reflects the value delivered per engineering hour saved and the size of the program being managed — multi-million dollar contracts for tools on major aerospace programs are not unusual. A project management or per-program license structure is also possible (inferred). The $3.5M raised in August 2025 suggests the company is at early-revenue or pre-revenue stage with the funding used for product development and initial customer acquisition.

## Competitive Landscape

The primary alternatives are legacy enterprise ECAD tools: Zuken E3 (strong in automotive and aerospace harness design but legacy UX and expensive configuration), CATIA Electrical (Dassault Systemes, extremely powerful but requires CATIA infrastructure and high licensing costs), and Mentor Graphics (now Siemens EDA, similar enterprise pricing and complexity). All of these are desktop-based, expensive, require professional services for configuration, and are not designed for the collaborative cloud-native workflow that engineering teams at modern aerospace startups expect. On the more modern end, there is no established player that has built the system-level collaborative ECAD tool that Artifact is attempting — the closest analogy would be Figma for hardware (collaborative, cloud-native, version-controlled) applied to avionics rather than UI design. The commercial ECAD tool for PCBs (Altium) has no credible system-level product. This is a genuinely uncontested market position if the product delivers on its claims.

## Expansion Path

The immediate expansion path within aerospace and defense is to broaden from electrical system design into adjacent phases of the engineering lifecycle: requirements management (connecting design choices to system requirements), test and verification tracking (connecting the design to the test procedures that validate it), and manufacturing execution (connecting the design artifacts directly to production work orders). Each of these is currently managed in separate tools with no live connection to the design database. Beyond aerospace, the same product architecture applies to automotive (EV wiring harnesses), robotics (complex actuator and sensor wiring), and naval systems — each of which has similar system-level electrical complexity and similar inadequacy of existing tools.

## What Is Missing from Public Data

Revenue, customer count, and deal sizes are not publicly disclosed. The company is very early (founded 2025, team of 3) so most commercial metrics would not yet be material. The specific AI capabilities referenced in the company description ("verifiable AI copilot") are not detailed on the public website — the AI features appear to be in development rather than shipped. The list of current customers is under NDA. The gap between the current product (collaborative ECAD workspace) and the full vision (AI copilot with verification and auto-generation across the full engineering lifecycle) is not explicitly quantified.

## Founder Interview Questions

1. You describe customers from aerospace and defense under NDA — can you characterize the types of programs (satellite, aircraft, ground vehicle), the stage of those programs (design phase, production), and what specific pain points those customers said they were solving by adopting Artifact?
2. The "verifiable AI copilot" in your description sounds like a core differentiator, but the website shows a collaborative ECAD workspace as the current product — what AI features are currently shipped, and what remains on the roadmap?
3. You raised $3.5M in August 2025 — what are the specific milestones that funding is designed to achieve, and what do you need to prove to raise a Series A?
4. ITAR and CUI compliance are critical for your primary market — what certifications, accreditations, and legal structures have you established, and what is the limiting factor in expanding your compliance posture to handle higher classification levels?
5. At three people total, how are you prioritizing between product depth (more features for existing customers), product breadth (supporting more use cases like test, sustainment, procurement), and commercial execution (sales cycles, customer success)?
6. Altium, Cadence, and Siemens EDA have enormous installed bases and enterprise relationships — what is your wedge into an organization that already uses these tools, and at what point does Artifact replace them versus complement them?
7. The design change management workflow (branch, snapshot, freeze release) is analogous to Git for code — have you encountered resistance from hardware engineers who are not used to version-controlled design workflows, and how have you handled that adoption friction?
8. What is your current ARR, and at what ARR level do you believe the product is proven enough to raise a significant growth round?
9. Hermeus is a potential reference customer given Antony's background there — have you sold to them, and if so, what was the nature of the engagement, and if not, why not?
10. Defense tech companies like Anduril, Shield AI, and Joby Aviation are building complex avionics systems at startup speed with startup hiring constraints — are these your primary early-growth targets, and what is your sales motion (inbound, outbound, conference-driven)?
