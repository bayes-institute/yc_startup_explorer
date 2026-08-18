# Aurorin CAD — VC Analyst Investment Memo

**YC Batch:** W26 | **Location:** San Francisco, CA | **Category:** Developer Tools, CAD, AI
**Team:** 1 (Michael Baron - Founder) | **Founded:** 2026 | **Website:** aurorincad.com
**Data Confidence:** Medium — YC profile and crawled website both provide substantive product framing. Single founder with impressive SpaceX background. Very early stage (W26, solo founder, founding year 2026).

---

## Industry Reality and Underlying Pain

Computer-Aided Design (CAD) software is the foundational tool of mechanical engineering — every physical product that is designed, from satellites to surgical instruments to consumer electronics, is created in a CAD system before being manufactured. The global CAD software market is estimated at $10-12 billion annually. Despite this scale, the dominant CAD software platforms are built on software kernels — the underlying geometric computation engines — that were developed in the 1980s. The two primary kernels in widespread use are Parasolid (owned by Siemens, used by Solidworks, NX, Siemens PLM) and ACIS (owned by Spatial, used by Fusion 360 and others). These kernels encode decades of engineering knowledge and are extraordinarily feature-rich, but they are fundamentally single-threaded, poorly parallelized, and architecturally constrained by design choices made before multicore processors, GPUs, and AI existed.

The performance consequences are severe and widely documented among mechanical engineers. Opening a complex assembly in Solidworks or NX can take 4+ hours — this is not hyperbole but a known and accepted frustration among engineers working on large assemblies. Rebuilding a complex parametric model after a change to a base feature can trigger a cascade of downstream recomputations that takes minutes to hours. Engineers working on complex aerospace or automotive assemblies routinely schedule rebuilds to run overnight.

Beyond performance, CAD software is notoriously difficult to learn and painful to use. The feature tree (the parametric history of all modeling operations) is brittle — changes to early features in the history often break downstream features in ways that require extensive manual repair. The user interface of most CAD tools is cluttered with hundreds of functions accessible through nested menus and toolbars that took years of training to navigate effectively. The learning curve for professional-grade CAD is measured in years, not weeks.

Aurorin's website captures this precisely: "CAD is how engineers design satellites, robots, cars, and everything in between. But today's tools make you wait on rebuilds, fight cluttered interfaces, and work around limits inherited from decades ago."

## Why This Problem Deserves a Company Now

The enabling condition for a ground-up CAD rebuild in 2026 is the convergence of three factors that did not exist when the current dominant CAD kernels were written. First, modern hardware: contemporary CPUs have 16-128 cores available for parallel computation, and GPUs have thousands of compute cores. A CAD kernel written from scratch in 2026 can be designed to exploit this parallelism natively, rather than retrofitting it onto a single-threaded legacy architecture. Second, AI integration: large language models can now understand geometric descriptions, translate natural language design intent into parametric operations, and assist with design decisions in ways that are genuinely useful rather than gimmicky. A CAD system built from the ground up with AI as a core component (not bolted on) can integrate AI assistance into the fundamental modeling workflow. Third, modern developer tooling: Rust, modern graphics APIs (Vulkan, Metal), and advances in geometric computing research since the 1980s provide the tools to build a high-performance CAD kernel that was not available when Parasolid and ACIS were written.

Michael Baron's background is precisely tailored to this challenge: three SpaceX internships working on Raptor combustion simulation (computationally intensive physics simulation), Dragon GNC (embedded systems and real-time computation), and Starshield flight software (aerospace-grade software engineering), plus GPU driver performance work at Apple. This is an unusually strong technical background for a solo founder attempting to build a new CAD kernel — the specific combination of aerospace engineering domain knowledge (understanding what engineers need from CAD) and GPU/systems programming expertise (knowing how to build high-performance computation systems) is rare.

## What Customers Did Before

Mechanical engineers before Aurorin use one of the incumbent CAD platforms. For high-end professional use in aerospace and automotive, NX (Siemens) and CATIA (Dassault Systemes) are dominant. For product design and manufacturing in mid-market companies, Solidworks is the standard. For smaller companies, startups, and makers, Fusion 360 (Autodesk) and Onshape provide cloud-based options. All of these systems share the same fundamental architectural constraints: they are built on 1980s kernels, are primarily single-threaded for complex operations, and have UI paradigms that date to when screens were much smaller and inputs were primarily mouse-based.

Engineers work around performance limitations by splitting large assemblies into sub-assemblies, suppressing features during editing, and running rebuilds during breaks. They work around the brittleness of parametric history by using direct editing modes (breaking parametric linkages) for quick changes at the cost of losing design intent. These workarounds are so normalized that most engineers do not even consciously recognize them as workarounds — they are simply "how CAD works."

## Product Mechanics

Aurorin is described as "a completely new CAD system — fast, thoughtfully designed, and AI-native from day one. Built for modern hardware and the way engineers work today." The website describes several specific capabilities:

Performance: "Engineers shouldn't wait on their tools. Aurorin takes full advantage of modern CPUs and GPUs, so parts that take hours to load elsewhere open instantly." This is a direct hardware-exploitation claim — the system is designed to use all available parallelism rather than running single-threaded.

AI integration: "AI is built into the foundation, not bolted on later. Seamlessly combine direct editing with a chat interface to design complex parts at incredible speed." This suggests a hybrid modeling workflow where natural language commands and direct geometry manipulation work together within the same parametric system.

Design: "Powerful software should also be intuitive and enjoyable to use. Every interaction is designed to keep you moving — so large, complex parts stay fast and approachable no matter the scale." This is a UX commitment that is notably absent from incumbents who prioritize feature coverage over usability.

The custom kernel is described in the YC profile as "parametric and B-Rep driven" — B-Rep (Boundary Representation) is the standard geometric representation for solid modeling, and parametric means design parameters drive geometry rather than fixed coordinates. Building a new B-Rep kernel from scratch is an enormous technical undertaking that very few teams have attempted since the 1980s-90s when the current kernels were created.

## Key Wedge and Differentiation

The key wedge for Aurorin is the promise of native speed on modern hardware — "parts that take hours to load elsewhere open instantly" — combined with AI-native design capability. This is the positioning Aurorin has selected, framed on the website as "The first modern CAD software." The tagline in the YC profile — "Claude code for Mechanical Engineers" — is telling: it compares Aurorin to Claude Code, the AI coding assistant, suggesting that Aurorin aims to do for mechanical design what AI coding tools have done for software development.

The differentiation from existing cloud-based CAD platforms (Onshape, Fusion 360) is the kernel-level performance and AI integration. Onshape and Fusion 360 run on modern infrastructure but use similar geometric kernels to their desktop counterparts. The differentiation from incumbent desktop platforms is both performance and AI. No existing platform offers both native GPU-accelerated geometry computation and LLM-based design assistance built into the core modeling workflow.

## Customer Profile

The primary target customer for Aurorin appears to be individual engineers or small engineering teams at hardware startups, aerospace companies, robotics companies, and advanced manufacturing firms — environments where both design iteration speed and complex assembly performance are critical. The "Download for free on Mac and Windows" framing suggests a bottom-up, developer-style adoption motion rather than top-down enterprise sales. This is consistent with how AI developer tools like Cursor spread: free individual access creates adoption that then converts to paid team licenses.

The evaluator is the mechanical engineer who experiences the performance and UX pain directly. The buyer (once past the individual adoption phase) would be an engineering director or head of mechanical design.

## Business Model and Pricing

Not disclosed. Given the developer-tool positioning and free download offer, the most likely model (inference) follows the freemium pattern: free for individual users (possibly with project or export limitations), paid for team collaboration features, higher-tier plans for enterprise deployments with advanced features, security, and support. This is consistent with how Onshape, Fusion 360, and other newer CAD platforms have gone to market.

## Competitive Landscape

The primary incumbents are Solidworks (Dassault Systemes), NX (Siemens), CATIA (Dassault), Fusion 360 (Autodesk), and Onshape (PTC). Each has massive installed bases, extensive feature libraries, and deep integration with manufacturing workflows. The switching cost from an incumbent CAD platform is extremely high — companies have years of existing part files in proprietary formats, trained workforces, and IT infrastructure built around specific platforms. Convincing an existing Solidworks user to switch entirely is a multi-year process.

This is the central challenge for Aurorin: the incumbent moat is more about installed-base lock-in than technical superiority. The AI-augmented approach and performance improvements can win new users (engineers starting fresh at new companies), but capturing existing users requires compelling migration stories.

## Expansion Path

Aurorin's expansion path likely follows the pattern of successful developer tools: land with individual engineers who evangelize within their organizations, build team collaboration features that convert individual usage to team subscriptions, then expand to enterprise contracts with security and compliance features. The initial target is likely hardware startups and aerospace/robotics companies where modern engineering culture is strong and the performance pain is most acute. From there, the expansion follows the adoption of AI-native workflows more broadly into manufacturing engineering.

## What Is Missing from Public Data

As a solo founder in a W26 batch, Aurorin is at an extremely early stage. No customers, no revenue, and no technical benchmarks are publicly available. The specific capabilities of the current system versus what is planned are unclear. The CAD kernel development is described as complete enough for download, but the completeness of feature coverage relative to incumbent systems (which have decades of accumulated features) is not quantified. Import/export compatibility with existing CAD file formats (STEP, IGES, Solidworks native formats) is not described.

## Founder Interview Questions

1. What specific CAD operations are currently supported in Aurorin, and how complete is the parametric feature set relative to Solidworks or Fusion 360?
2. What is the measured performance difference for complex assembly loading and rebuild compared to incumbent systems — what benchmark test demonstrates the "hours to instant" claim?
3. How does the AI integration work mechanically — is it translating natural language to parametric feature commands, directly manipulating B-Rep geometry, or something else?
4. Import and export compatibility is critical for adoption — which file formats does Aurorin currently support (STEP, IGES, Solidworks, Fusion 360 native)?
5. Building a CAD kernel from scratch is an enormous technical undertaking — what specifically about your SpaceX and Apple background prepared you for B-Rep geometric computing?
6. Who are your earliest users, and what kind of parts or assemblies are they designing?
7. The positioning as "Claude Code for Mechanical Engineers" implies AI-assisted design is the core value proposition — how developed is the AI component relative to the kernel itself?
8. How are you thinking about the switching cost problem — what would cause an existing Solidworks user to migrate to Aurorin?
9. What is the business model — freemium individual download, team subscription, or something else?
10. As a solo founder in a notoriously hard technical domain, how are you thinking about team building — who are the first few hires that would most accelerate progress?
