# Structured AI -- Investment Memo

**Batch:** F25 | **Status:** Active | **Team:** 10 | **HQ:** New York City, NY
**Raised:** $4.2M seed (June 2026) | **YC Partner:** Tom Blomfield
**Founders:** Forbes 30 Under 30 (Europe, 2026)

---

## 1. Industry Reality and Underlying Pain

The architecture, engineering, and construction (AEC) industry produces and consumes an extraordinary volume of technical drawings. A modern commercial building project generates thousands of sheets across multiple disciplines -- architectural, structural, mechanical, electrical, plumbing, civil -- each drawing dependent on the others in ways that are not explicitly coded but must be manually verified. The consequence of errors in a drawing set is not aesthetic: a missing fire rating on a wall assembly, a duct conflicting with a structural beam, a schedule inconsistency between an architectural plan and an electrical plan -- each becomes a Request for Information (RFI), a change order, or field rework. Industry data consistently shows that construction rework accounts for 5-20% of total project costs, and a substantial fraction is traceable to errors that were in the drawing set before construction began.

The traditional defense is a senior QA/QC reviewer -- typically a licensed professional (PE or AIA) -- who reads every sheet with a red pen during the final days before a bid or permit submission. This reviewer is expensive, scarce, exhausted by deadline pressure, and human: they miss things, particularly across discipline boundaries where errors require holding two drawings in mind simultaneously. The problem has worsened as buildings have grown more complex, BIM has increased drawing output volume, and project schedules have compressed delivery timelines.

---

## 2. Why This Problem Deserves a Company Now

Three developments make 2025-2026 the right time. First, multimodal AI capable of reading and reasoning about architectural drawings -- both as PDFs and as structured data from Revit models -- reached sufficient quality in 2024 to produce actionable findings rather than generic commentary. Second, the AEC industry's digitization has crossed a threshold: the majority of drawing sets for commercial work are now produced in Revit or equivalent BIM software, making machine-readable input available at scale. Third, liability pressure on AEs is intensifying -- professional liability insurance costs have risen sharply, and insurers are beginning to inquire about quality assurance processes, creating a financial incentive beyond time savings for firms to adopt systematic QA/QC tooling.

The specific window Structured AI occupies is the gap between the BIM tools (Autodesk Revit, which does some clash detection) and the humans reviewing the output. Revit native clash detection finds physical conflicts in 3D geometry; it does not read schedules, verify code compliance, check notes for consistency, or compare discipline drawings at the semantic level. That gap is exactly where Structured AI operates.

---

## 3. What Customers Did Before

Before Structured AI, firms used a combination of: manual page-by-page review by senior engineers and architects (expensive, error-prone under deadline pressure, not scalable to full project volume); Bluebeam Revu for PDF markup and version comparison (useful for tracking changes but not intelligent -- it shows differences, not whether differences are errors); Autodesk Construction Cloud and PlanGrid for document management and RFI tracking (handles the workflow after errors are found, not the detection itself); and internal quality checklists maintained in Word or Excel that depended entirely on the reviewer's diligence. Many firms conducted spot-check reviews where a senior engineer reviewed 20-30% of sheets under time pressure. The cost of what was missed materialized as field change orders at 5-10x the cost of a pre-construction fix.

---

## 4. Product Mechanics

Structured AI ingests drawing packages in two formats: PDF drawing sets (the universal lingua franca of construction document delivery) and native Revit models (which carry richer structured data about elements, schedules, and relationships). AI agents are configured to the firm's specific standards -- learned from the firm's past drawing sets and from firm-specific checklists built in plain English -- then applied alongside the relevant building codes (IBC, NFPA, local amendments) for the jurisdiction and building type.

The platform returns a prioritized list of findings: each finding is cited to its exact location on the specific sheet, accompanied by a description of the issue and a recommended fix, with a full audit trail for verification and accountability. Performance metrics stated: 20 minutes to review a full drawing set (versus hours or days for manual review); 9 in 10 findings triaged by client engineers are confirmed as real issues; 6x fewer issues reach the field. Clients can chat with their drawings to get sourced answers to natural-language questions and build custom checks in plain English. Named customers include Salas O'Brien, Syska Hennessy Group, and Auld & White Constructors -- all mid-to-large AEC firms with significant drawing volumes.

---

## 5. Key Wedge and Differentiation

The primary wedge is domain specificity. Generic AI tools can read PDFs; they cannot reliably interpret a reflected ceiling plan, understand what a wall type designation means in the context of a project specification, or know that the UL design number cited in a wall schedule must match the fire rating shown on the floor plan. The value of Structured AI is training and prompt engineering specific to construction drawing conventions, building codes, and AEC workflows. The custom checks feature -- where firms define their own QA rules in plain English -- creates a firm-specific flywheel: the more a firm uses it, the more Structured AI captures that firm's institutional standards, increasing switching costs.

The Revit native integration is a technical differentiator. Revit model data is richer than PDF data -- it contains element properties, relationships, and schedule data that a PDF cannot represent. Building AI that ingests both formats and reasons across them is harder than PDF-only, creating a higher barrier to replication by generalist AI tools. The audit trail on every finding addresses the professional liability concern directly.

---

## 6. Customer Profile

The primary buyer is a QA/QC manager, director of engineering, or principal at a mid-to-large AEC firm -- specifically on the engineering side (MEP, structural) where drawing volume is highest and error cost is greatest. The named customer firms (Salas O'Brien, Syska Hennessy, Auld & White) suggest the current focus is on MEP engineering and construction management segments. Project size is a natural qualifier: a 20-sheet residential renovation has insufficient volume to justify the platform; a 500-sheet commercial office, hospital, or data center has obvious need.

---

## 7. Business Model and Pricing

Pricing is not publicly disclosed. The stated sales process -- intro call and live demo, then a pilot on the firm's own drawing sets with checks built to their standards -- is a classic enterprise SaaS discovery-and-pilot motion. The custom check-building feature suggests a platform fee plus configuration services component. The $4.2M seed raise and team of 10 is consistent with a company building toward a first enterprise sales motion rather than a self-serve PLG model.

---

## 8. Competitive Landscape

The AEC technology market has several adjacent players, but specific QA/QC for drawing sets is thinly contested. Competitors include: Autodesk Construction Cloud, which handles document management and clash detection in 3D BIM but not 2D drawing QA/QC; Bluebeam, which is the dominant PDF markup tool for AEC but has no AI review capability; Procore, which manages construction workflows but does not review drawings; and emerging AI startups (Archistar, Alice Technologies) focused on other AEC segments. The most credible competitive threat is Autodesk itself, though Autodesk product velocity in this area has historically been slow.

---

## 9. Expansion Path

The immediate expansion path is geographic (UK and European AEC markets, where the founders have connections through Oxford and the Forbes recognition) and by building type (the current product appears optimized for commercial; healthcare and data center are adjacent verticals with higher drawing complexity and greater cost of errors). A second expansion vector is temporal: from pre-bid QA/QC (current) to RFI management during construction to as-built documentation review at project close. Longer term, the firm-specific standards learned by the platform are the seed of a broader engineering knowledge management system.

---

## 10. What Is Missing from Public Data

Pricing and contract structure are undisclosed. Revenue and ARR are not public. The 9-in-10 finding confirmation rate and 6x fewer field issues are compelling metrics but need context: what is the baseline comparison, how is the denominator defined, and are these from one pilot or across the customer base? The scope of code compliance checking -- which codes, which editions, which jurisdictions -- matters enormously in AEC because code knowledge is highly local and constantly updated. Whether the AI can handle project-specific specifications (which overlay and modify standard codes) is a critical technical question. The pilots referenced in the sales process suggest many customers may still be in a pre-commercial stage.

---

## 11. Founder Interview Questions

1. The named customers -- Salas O'Brien, Syska Hennessy, Auld & White -- are impressive reference points for an early-stage company. What is the commercial status of each relationship: are they paying, on pilot, or design partner arrangements, and what is the average contract value?

2. Your 9-in-10 finding confirmation rate is a strong accuracy claim. What is the false negative rate -- the percentage of real errors Structured AI misses in a drawing set -- and how do you measure it given that you only find out about missed errors when they become field problems?

3. Building codes are highly local and updated on irregular cycles. How do you maintain code currency -- is it a manual update process, and which jurisdictions are you currently covering with confidence?

4. The Revit native integration is a significant technical differentiator. What percentage of your current customers deliver drawings as Revit models versus PDFs, and does the accuracy of findings differ materially between the two input formats?

5. Autodesk is the most credible competitive threat through the ACC and Revit ecosystem. Have you had any conversations with Autodesk regarding partnership or acquisition interest, and how do you think about building on top of their platform versus building alongside it?

6. The AEC sales cycle can be long -- professional services firms are conservative buyers and often require internal approvals from principals. What is your average sales cycle length from first contact to signed contract, and what event or trigger most reliably accelerates it?

7. Raymond Zhao has a quant background at Goldman Sachs, and Issy Greenslade has an investment banking background. How has that financial and quantitative training influenced how you built the AI system, and what does Brandon Abreu Smith's NeurIPS paper background contribute to the technical approach?

8. You describe custom checks built in plain English. What is the interface for building them -- is it truly self-serve for non-technical QA managers, and how do you ensure the AI interprets the custom check intent correctly and consistently?

9. Construction drawing sets for large projects can run 2,000-5,000 sheets. What is the performance (accuracy and speed) of the platform at that scale, and have you tested against projects of that size with named customers?

10. The AEC market is fragmented -- very few firms have more than 1,000 employees, and the long tail is tens of thousands of small practices. Is your go-to-market focused on capturing large firms first (higher ACV, longer sales cycle) or seeding across mid-market practices, and what does your pipeline look like across those segments today?
