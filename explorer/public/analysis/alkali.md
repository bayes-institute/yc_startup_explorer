# Alkali — VC Analyst Investment Memo

**YC Batch:** P25 | **Location:** Houston, TX | **Category:** Construction Tech / AI / B2B Design Tools
**Team:** 2 | **Founded:** 2025 | **Website:** https://alkali.engineering
**Data Confidence:** Medium — Website crawled with good product detail; blog posts with specific feature descriptions available; customer logos visible (ASW, D5 Iron Works, Arcline, IWP); no pricing page found.

---

## Industry Reality and Underlying Pain

Structural steel estimation is one of the most labor-intensive and error-prone workflows in construction. Before a steel fabricator can bid on a project, an estimator must work through architectural and structural engineering drawings — PDF bid sets that can run to hundreds of sheets — and perform a "takeoff": counting every beam, column, brace, base plate, and connection in the drawing set, recording its dimensions, material grade, camber specifications, and stud requirements, and then pricing that bill of materials for fabrication, delivery, and erection.

A single commercial construction project might have thousands of individual steel members. A competent estimator can typically process a small project in a few days and a large project in several weeks. The process is manual: the estimator opens each structural sheet in a PDF viewer, identifies each steel element by reading the drawing notation, manually logs the count and specifications in a spreadsheet or specialized takeoff software, and cross-references details and schedules throughout the drawing set. This is cognitively intensive work that requires deep knowledge of structural drawing conventions, steel specification standards, and fabricator capabilities.

The error rate in manual takeoff is significant. Missed items, transposed dimensions, and specification misreadings cause underbids that create project losses or overbids that lose the contract. Revisions — when the engineer issues addenda during the bid period — require the estimator to identify what changed, which in a large drawing set can be harder than doing the original takeoff. The revision problem is particularly painful: a late addendum that changes 30 beams two days before bid due requires rapid re-evaluation that the current manual process handles poorly.

The skilled estimator shortage compounds the problem. Construction in general faces a significant skilled labor shortage, and estimating specifically requires years of experience to do well at scale. Fabrication shops and subcontractors compete for a limited pool of experienced estimators, which means takeoff throughput constrains how many projects a shop can bid.

## Why This Problem Deserves a Company Now

The enabling condition for Alkali is the maturation of computer vision and document intelligence models capable of parsing structural engineering drawings at the level of detail required for takeoff. Steel structural drawings are standardized in their notation (AISC standards, common drawing conventions) but require context — a beam designated "W14x48" carries specific weight, depth, flange, and web specifications that an AI needs to understand in the context of the drawing's section marks, detail references, and schedule tables.

Recent advances in multimodal AI (vision-language models) and the specific fine-tuning possible on structural drawing datasets have made it plausible to automate the identification and measurement of steel elements from PDF drawings with the accuracy required for a commercial bid. The blog post on "Automated Column Detection (Beta)" confirms Alkali has a working column scanner that "finds and sizes columns directly from bid sets" — a meaningful technical milestone.

The construction tech category has generally lagged software adoption compared to other industries, creating a large greenfield opportunity for well-designed point solutions that solve specific, acute workflow problems without requiring enterprise-wide technology adoption.

## What Customers Did Before

Before Alkali, steel estimators used a combination of general-purpose PDF markup tools (Bluebeam Revu being the dominant one in construction), specialized estimating software (PlanSwift, Trimble, On-Screen Takeoff), and spreadsheets for the calculations. None of these tools had AI-assisted element detection: the estimator still had to manually identify each element in the drawing and click to record it.

Bluebeam Revu is essentially a very good PDF markup tool — it allows the estimator to place stamps, count elements by clicking, and measure dimensions by drawing lines on the PDF. It dramatically speeds up the recording workflow compared to paper but does not automate the identification step. The estimator's eye and brain still do the work of finding every beam and column.

The "Baltimore Speed Run" demo video referenced on the Alkali website — positioning their tool as dramatically faster than the baseline — is almost certainly benchmarked against a Bluebeam-style manual workflow.

## Product Mechanics

Based on the crawled website content and blog posts, Alkali's product works as follows: an estimator uploads a PDF bid set to the Alkali platform. The AI then processes the structural sheets, automatically identifying and extracting steel elements — beams, columns, bracing, base plates — including their designation (W-shape, HSS, etc.), dimensions, length, camber specifications, and stud counts. The blog describes a "Beam Scanner" that "quickly turns structural sheets into auditable steel takeoffs" and a "Column Scanner" that "finds and sizes columns directly from bid sets."

The result is presented as an "Estimodel" — what appears to be a 3D visualization or model of the identified steel elements — which serves two purposes: as a quality control tool for the estimator to catch missed items, and as a shareable artifact so that all team members are reviewing the same information. The platform also includes revision tracking ("Automatically identify changes. Keep estimates accurate through every addendum"), which addresses one of the most painful parts of the estimating workflow.

The platform is designed for team collaboration ("A shared workspace for collaboration and estimating"), which extends the value beyond the individual estimator to the broader project delivery team.

The blog post on nesting — minimizing material waste in steel fabrication — hints at a future capability beyond takeoff into the fabrication optimization workflow: "Material waste eats away at a fab's margins. We describe how to minimize this with effective nesting." This suggests Alkali sees the full fabrication workflow, not just estimating, as the long-term product territory.

## Key Wedge and Differentiation

Alkali's primary wedge is accuracy and speed in automated steel element detection from PDF drawings. The specific claim — "cut your takeoff time in half" — is a concrete, testable, and compelling value proposition for estimators whose time directly constrains how many projects their shop can bid. Unlike generic AI tools (ChatGPT), Alkali is trained on structural drawings and understands steel-specific notation, making it dramatically more useful for the specific workflow than a general-purpose AI assistant.

The intelligent search feature ("Find and understand details — intelligent search across massive bid sets") addresses a distinct and significant pain point: bid sets for large projects can have hundreds of sheets, and finding a specific detail or schedule referenced in a structural note requires the estimator to hunt through the entire set. AI-powered search that understands structural drawing conventions is genuinely time-saving.

The customer logos on the website (ASW, D5 Iron Works, Arcline, IWP) represent actual steel fabricators and subcontractors, confirming real enterprise adoption. The P25 (Spring 2025) batch timing suggests Alkali is early in its go-to-market but already has paying customers.

## Customer Profile

The primary user is the lead estimator or project manager at a structural steel fabricator or subcontractor. Structural steel fabricators range from small shops with 10-20 employees to large operations with 500+. The buyer is typically the owner or VP of estimating at these companies, who is acutely aware of the throughput constraint that estimating represents.

The Houston, TX location is deliberate: Texas is one of the largest construction markets in the US, with active commercial, industrial, and infrastructure development, and has a concentration of steel fabricators serving the region's construction and energy sectors.

The customer base is predominantly small-to-midsize fabricators and structural subcontractors who are too small to build or buy enterprise software but large enough to pay for a workflow tool that saves meaningful estimator hours. Enterprise general contractors who self-perform structural work (relatively rare) could be a secondary market.

## Business Model and Pricing

No pricing information is available on the Alkali website. Given the product category — professional estimating software for construction subcontractors — a per-seat subscription model is likely, with pricing potentially in the range of $200-$1,000/month per estimator seat (inference). Construction software in this category (PlanSwift, On-Screen Takeoff) typically prices in this range. If Alkali's AI accuracy is meaningfully better than alternatives and saves half of the estimator's time, a willingness to pay toward the higher end of this range is plausible.

There may also be a project-based pricing component — charging per project or per drawing set processed — which would align revenue with customer usage and lower the entry barrier for smaller shops that bid fewer projects per month (inference).

## Competitive Landscape

The primary competition in the estimating software market is Bluebeam Revu (owned by Nemetschek), which is the dominant PDF tool in construction with widespread adoption but no AI element detection. PlanSwift and Trimble's estimating suite offer more structured takeoff workflows but similarly lack AI automation for element detection. Square Takeoff and On-Screen Takeoff are additional specialized estimating tools in this space.

The AI construction takeoff market is emerging rapidly. Buildots (funded) focuses on progress monitoring rather than estimating. Togal.AI focuses on automated floor plan takeoff (architectural, not structural). Procore (established ERP for construction management) has announced AI features but is not a structural steel specialist.

The specific niche of structural steel — differentiated from general construction takeoff by the complexity of drawing notation and the specificity of element types — is a defensible focus. Most general construction AI tools are trained on architectural drawings and floor plans, not structural engineering drawings with complex beam-column framing and connection detail references.

## Expansion Path

From its current position as a steel takeoff automation tool, Alkali has several logical expansion paths. The most direct is expanding the element types covered — moving from beams and columns to connections, embed plates, handrail systems, and other secondary steel that also appears in bid sets. The nesting capability teased in the blog suggests an expansion into fabrication optimization, which would integrate Alkali with fabrication shop software and potentially with CNC equipment. A third path is moving up the construction value chain to general contractors and owners, who are the ultimate buyers of the steel but whose primary pain is the accuracy of bids they receive from fabricators.

Geographically, the Houston base is a strong starting point for national expansion to other high-construction markets (Dallas, Phoenix, Atlanta, Denver).

The long-term vision hinted at in the company description — "Automating takeoff, estimation, detailing, and value engineering" — suggests Alkali aspires to own the full steel engineering and fabrication workflow, potentially including structural detailing (creating shop drawings from design drawings), which is a separate and equally labor-intensive process currently done by specialized detailers using tools like Tekla Structures.

## What Is Missing from Public Data

Pricing and ARPU are not disclosed. Customer count beyond the four visible logos is not specified. Accuracy metrics for the AI element detection (what percentage of elements are correctly identified vs. requiring manual correction?) are not published, which is the central question for validating the time-savings claim. Whether the tool currently handles all common steel section types (W-shapes, HSS, wide flange, angles, channels, plates) or only a subset is not clear from the crawled content. Integration with downstream estimating and ERP systems is not described.

## Founder Interview Questions

1. The blog mentions automated column detection in beta — what is the current element detection accuracy (true positive rate and false positive rate) for beams and columns in a typical bid set, and how does this compare to what a human estimator achieves?

2. You claim to cut takeoff time in half — do you have measured data from customers on actual time savings, and what does a typical project takeoff look like before and after Alkali?

3. Your customer logos include ASW, D5 Iron Works, Arcline, and IWP — are these paying customers or pilot users, and what does your current monthly recurring revenue look like?

4. The nesting post hints at fabrication optimization as a next product area — is that currently in development, and what is the integration path with existing fab shop software (FabSuite, Tekla, SDS/2)?

5. Bluebeam Revu has enormous penetration in construction — do your current customers use both Bluebeam and Alkali simultaneously, or is Alkali a replacement?

6. Structural drawing sets include architectural, civil, mechanical, and structural sheets — how does the AI know which sheets to process, and how does it handle projects where structural steel notation deviates from standard AISC conventions?

7. Addendum handling is a major pain point — how does the revision detection feature work technically, and what is the false positive rate for detecting changes versus unchanged elements?

8. Both founders have chemical engineering backgrounds, not structural engineering or construction — how did you develop the domain expertise required to train a model on structural steel drawings, and who are your domain advisors?

9. What is your pricing model, and at what unit economics does the business become self-sustaining?

10. The long-term description mentions detailing (shop drawings) as a future capability — is that a realistic AI target given the required geometric precision, and what partnerships would enable that expansion?
