# Adam -- VC Analyst Investment Memo

**YC Batch:** W25 (Winter 2025) | **Location:** San Francisco, CA | **Category:** Hardware / Design / AI
**Team:** 4 employees | **Founded:** 2025 | **Website:** https://adam.new
**Data Confidence:** Medium -- website extensively crawled with product details, integrations, and use cases;
$4.1M seed round confirmed (TQ Ventures lead); open-source CADAM editor confirmed on GitHub;
YC group partner Brad Flora

---

## Industry Reality and Underlying Pain

Computer-Aided Design (CAD) is the foundational software of the hardware world.
Every physical product -- from consumer electronics to medical devices to aerospace components --
begins as a 3D model in a CAD tool. The leading platforms are Autodesk Fusion, Onshape, SolidWorks, and CATIA.
These tools have been continuously developed for 30+ years and are deeply embedded in engineering workflows,
manufacturing relationships, and supply chain systems.

The problem is that CAD tools are extraordinarily slow for the humans who use them.
The interface paradigm -- click a feature, enter a dimension, select a face, apply a constraint --
was designed around the limitations of 1990s computing.
Executing even a simple change (thicken this wall, add a boss, change the fillet radius)
requires navigating complex menus, remembering the correct command sequence,
and rebuilding the feature tree if earlier decisions were made suboptimally.
Hardware engineers routinely describe CAD as one of the biggest time sinks in product development:
a mechanical engineer might spend 40-60% of their working hours in CAD,
much of it on mechanical operations (moving geometry, cleaning up feature trees, reconciling BOMs)
that require skill and time but not engineering judgment.

The adjacent pain is even more substantial: the tasks around CAD that are equally slow.
Writing a Request for Quotation (RFQ) for a supplier requires pulling part specifications from CAD,
formatting them for the supplier's requirements, and sending them individually.
Maintaining a Bill of Materials (BOM) requires manual reconciliation between CAD parts and the BOM database.
Preparing a design review package requires assembling drawings, renders, and specifications from multiple systems.
These tasks are not just slow -- they are interruptions to the engineering work that actually creates value.
In a hardware startup, where engineering velocity is existential,
these administrative drags on engineering time are extremely costly.

## Why This Problem Deserves a Company Now

The enabling condition for AI CAD is that vision models can now see and understand CAD geometry.
As stated in Adam's blog: the two tools needed to make AI CAD work are code generation
and screenshot interpretation, because the models can see now.
This is a specific technical insight: you can take a screenshot of the CAD model,
ask the model what to do with the geometry, have it generate parametric code to execute the change,
and apply the code to the CAD system via its API. The vision model acts as the geometry understanding layer.
This approach was not viable two years ago -- vision models were not capable of understanding
CAD geometry accurately enough to generate correct parametric operations.
The GPT-4V, Gemini Vision, and subsequent models changed this.

The second enabling condition is that all the major CAD platforms now expose programmable APIs:
Onshape's REST API and FeatureScript, Autodesk Fusion's API, SolidWorks API.
This means an AI layer can be built on top of existing tools rather than requiring replacement of the tool.
This dramatically lowers adoption friction -- engineers keep their existing CAD investment.

Adam's $4.1M seed round (TQ Ventures) and the co-founders' backgrounds
(Zach Dive from AI Research at Adept and Design at Berkeley;
Aaron Li from product design at VIVO, BMW, and NIO)
validate both the technical and design credibility of the team.

## What Customers Did Before

Hardware engineering teams before Adam used CAD tools exactly as they have been used for 30 years:
one click at a time, one operation at a time, one feature at a time.
For BOM management, engineers used Excel spreadsheets and manual reconciliation with PDM (Product Data Management) systems.
For RFQ generation, engineers wrote emails or filled out supplier forms manually,
copying specifications from CAD drawings and datasheets.
For design review packages, engineers assembled PowerPoint presentations with screenshots and drawings.
For part sourcing, engineers used supplier websites (McMaster-Carr, Digi-Key, Octopart) manually.
None of these tasks had AI assistance. The velocity of hardware product development
was limited by the mechanical efficiency of engineers clicking through CAD menus.

## Product Mechanics

Adam connects to CAD tools and PLM (Product Lifecycle Management) systems
through their APIs and reads the customer's geometry, BOMs, drawings, and revisions in real time.
The user messages Adam through Slack or email with natural language commands:
Thicken the sinking boss, Build the v3 BOM, RFQ the enclosure.
Adam executes the work and returns the real output:
a branched model edit in the CAD system, a reconciled BOM, an updated drawing, a render set, a drafted RFQ.
Each output is linked to its source and ready to ship or adjust.

The product has two specific components:
Adam Copilot (a plugin for Onshape and Autodesk Fusion that brings AI CAD assistance into the tool directly)
and Adam Workspace (a broader AI workspace connecting CAD, PLM, suppliers, and communication tools).
The Copilot enables: part editing from text prompts, selection context for geometry-aware commands,
feature tree optimization (deduplication and cleanup), and parametrization of ad-hoc models.
The blog post on the Bitter Lesson of AI CAD confirms the code generation + screenshot approach:
the AI generates parametric CAD code that is executed by the CAD platform, not geometry directly.

## Key Wedge and Differentiation

Adam's specific technical insight -- code generation plus screenshot = AI CAD --
is publicly documented in the blog and represents a clear and defensible technical position.
The approach of generating parametric code (not geometry directly) is important:
parametric models remain editable, maintain design intent, and integrate with PDM systems correctly.
Direct geometry generation (mesh editing, direct modeling) produces output that breaks
feature trees and is difficult to modify after the fact.

The positioning as an AI workspace for hardware teams (rather than just a CAD copilot)
expands the use case beyond CAD editing to include the full hardware workflow:
sourcing, documentation, design review, and supplier communication.
This broader scope increases the value per seat and the switching cost.

The open-source CADAM editor (available on GitHub) serves as a community-building and developer adoption tool:
it positions Adam as a company that understands the developer community
and contributes to the ecosystem rather than just extracting from it.

## Customer Profile

The primary customer is a hardware engineering team at a startup or mid-size company:
a 5-50 person hardware team building a physical product (consumer electronics, medtech, robotics, industrial equipment).
The buyer is the VP of Engineering or Hardware Lead who evaluates productivity tools.
The user is the mechanical engineer or hardware designer spending 40-60% of their time in CAD.
The pain is acutest at hardware startups where engineering velocity is existential:
a team that ships hardware 3 months faster has a significant competitive advantage.
Larger enterprises (Fortune 500 manufacturing companies) are also potential customers
but have longer sales cycles and more complex integration requirements.

## Business Model and Pricing

Pricing is not explicitly disclosed on the website (a pricing section exists but is not detailed in the crawled content).
Based on comparable AI engineering tools (inference): likely a per-seat SaaS subscription
in the range of $100-$500/seat/month for the professional tier,
with enterprise pricing based on seat count and integration requirements.
The $4.1M seed round suggests the company is still in early commercial development
and pricing may be in the process of being validated.

## Competitive Landscape

There is no direct competitor executing the same approach of code generation plus screenshot for CAD assistance.
Autodesk itself is building AI capabilities (Autodesk AI, acquired Spacemaker for generative design),
but these are generative design tools (AI generates design candidates) rather than task automation assistants.
Onshape has built some AI features but they are early-stage and limited in scope.
GitHub Copilot has established the AI code assistant category in software --
Adam's positioning is analogous: AI engineering assistant for hardware, not software.
Indirect competitors include general-purpose AI assistants (Claude, GPT-4) used informally by engineers,
and specific-purpose tools like BOM management software (Arena, Propel) and supplier sourcing platforms.

## Expansion Path

The most logical expansion is deepening integrations with more CAD platforms (CATIA, SolidWorks) and PLM systems (Windchill, Teamcenter, Arena).
Every additional CAD integration expands the total addressable market significantly,
as SolidWorks alone has millions of users.
The expansion from Copilot (AI inside CAD) to Workspace (AI across the entire hardware workflow)
is already underway and represents a move toward a full engineering operating system.
Physical AI and robotics is a mentioned use case:
robots need rapid design-test-iterate cycles that make engineering velocity even more critical.
The open-source CADAM editor could evolve into a community platform that drives bottom-up adoption
similar to how GitHub drove developer tool adoption through the open-source community.

## What Is Missing from Public Data

ARR and customer count are not disclosed.
Specific pricing tiers are not detailed in the crawled content.
The number of Copilot installs on Onshape and Fusion is not disclosed.
The specific AI models used (which foundation model for vision and code generation) are not disclosed.
Customer testimonials or case studies are not available on the website.
The commercial traction since the $4.1M seed round is not publicly documented.

## Founder Interview Questions

1. The Bitter Lesson of AI CAD blog post explains the screenshot plus code generation approach --
what is the accuracy rate of AI-generated parametric code on complex multi-feature operations,
and where does the system most often fail?

2. You support Onshape, Fusion, and SolidWorks via Copilot --
which platform has the most active users, and what is the breakdown of Copilot installs?

3. The $4.1M seed from TQ Ventures -- what is the current ARR, and what is the revenue goal
for the next 12 months?

4. You describe the use case as hardware teams shipping 10x faster --
do you have quantitative data on engineering time saved per seat per week,
and how do you measure this?

5. The BOM reconciliation and RFQ drafting use cases require integration with PLM systems --
which PLM integrations are you prioritizing, and how long does the average integration take?

6. SolidWorks has millions of users but is more complex to build on than Onshape (no cloud API) --
what is your plan for SolidWorks integration, and when will it be available?

7. The hardware engineering workflow involves IP protection concerns --
how do you handle customer CAD files in terms of data security, and do you store geometry?

8. The open-source CADAM editor is a community-building tool --
what is the GitHub star count and contributor community size, and how does the open-source usage
translate to commercial customer discovery?

9. Physical AI and robotics is mentioned as a use case --
do you have any robotics team customers, and what specific tasks are most valuable for them?

10. Autodesk, Onshape (now PTC), and Dassault Systemes are all building AI capabilities --
what prevents the CAD platform vendors from building the same copilot functionality and bundling it for free?
