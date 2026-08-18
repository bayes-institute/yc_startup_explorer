# Avoice — VC Analyst Investment Memo

**YC Batch:** W26 (Winter 2026) | **Location:** Not disclosed | **Category:** AI / Architecture / Professional Services Automation
**Team:** 2 founders (Chawin Asavasaetakul, Chawit Asavasaetakul) | **Founded:** 2025 | **Website:** https://avoice.co/
**Data Confidence:** Medium-High — website is detailed and shows real product features across multiple workflows. The claim of $300M in active projects on the platform and 250+ practices trusting Avoice provides useful calibration, though independent verification is not available.

---

## Industry Reality and Underlying Pain

Architecture firms operate at a fundamental mismatch between what they are trained to do — design — and what they actually spend most of their time doing. Industry surveys consistently show that architects spend 40 to 60 percent of their time on non-design work: writing and coordinating specifications, managing RFIs (Requests for Information) and submittals, tracking timesheets and fees, producing QA reports, managing project correspondence, and navigating the document-intensive process of getting a building from design to construction. This administrative burden is not incidental; it is structurally embedded in how buildings are delivered, and it scales linearly with project complexity and team size.

The architecture market is a $300B+ global industry but is deeply fragmented — the vast majority of firms are small (fewer than 20 people) and have neither the resources nor the technical capacity to build custom software. Legacy tools dominate: Autodesk Revit for BIM, Microsoft Word and Excel for specifications and fee tracking, email for correspondence management, and Bluebeam for drawing review. These tools were built for general professional use, not specifically for architectural workflows, and none of them are meaningfully connected to each other. The result is a practice that runs on institutional memory, email threads, and manual coordination — a structure that is both error-prone and resistant to scale.

The specific pain of specifications is illustrative. Specifications are the technical documents that define exactly how every material and assembly in a building must be built. They are typically hundreds of pages long, reference dozens of interdependent standards and product approvals, and must stay synchronized with drawings that change continuously throughout design development and construction documentation. When a product is substituted or a design decision changes, the specification must be updated — a change that can ripple through multiple sections and schedules. Most firms manage this manually, which produces inconsistencies that are discovered at the worst possible time: during construction, when a contractor builds something different from what was intended.

## Why This Problem Deserves a Company Now

The timing argument rests on two converging factors: the maturation of multimodal AI capable of reading and understanding architectural drawings, and the growing pressure on architecture firms to increase throughput without proportionally increasing headcount. On the AI capability side, models that can interpret drawing sheets, extract dimension strings, identify specified products, and cross-reference specification sections have only become viable in the last 18 months. The ability to "understand drawings" — which Avoice explicitly claims for its agents — is what separates a genuinely useful architectural tool from another document editor.

The second factor is economic pressure on firms. Architecture is a profession with thin margins: most firms operate at 5 to 15 percent net profit on fee revenue, with the largest cost being labor. Project overruns, which are common in complex projects, directly erode these thin margins. Automating document-heavy workflows — specifications, submittals, RFIs, timesheet aggregation — directly reduces the non-billable burden on licensed architects, who are both expensive and scarce. The ROI case is straightforward: a practice where senior architects spend less time on administrative tasks and more time on design and client management produces better work, retains talent more effectively, and delivers projects more profitably.

## What Customers Did Before

Architecture firms have historically addressed this burden through two mechanisms: junior staff allocation and productivity tool layering. Junior architects and architectural technicians are tasked with the bulk of specification writing, submittal review, and correspondence management, often as a form of professional apprenticeship. This is both expensive (junior salaries plus supervision cost) and increasingly difficult given talent shortages in the industry. Many firms report that junior staff spend the majority of their time on tasks that could be automated, while senior architects are pulled into administrative work to maintain quality control.

The productivity tool landscape has attempted to address specific pain points: SpecLink (now SpecLink+) and MasterSpec for specification writing (template-based, requires significant customization per project), Newforma and Procore for project management and RFI tracking, and various time-tracking tools for fee management. Each of these tools addresses one slice of the workflow but none are connected, none understand drawings, and none have the AI capability to contextualize changes across documents. The cost of this fragmented tool landscape is both the licensing fees across multiple platforms and the integration overhead of manually moving information between them.

## Product Mechanics

Avoice is described as an AI operating system for architecture practices, organized around five workflow categories: Specifications, Delivery (QA/RFIs/submittals), Practice (timesheets, fees, invoices, proposals), Project (tasks, timelines, email), and Knowledge (firm-specific institutional memory). The unifying claim is that AI agents within Avoice understand the specific context of the practice — its drawings, specifications, schedules, materials, codes, and research — rather than being generic AI assistants that require significant prompt engineering to be useful.

The specifications module is the most prominently featured. The platform automates the synchronization of specifications with drawing changes: when a product is substituted, the clause, schedules, and registers update together without a manual document chase. This addresses one of the most labor-intensive and error-prone aspects of architectural documentation. The drawing QA module performs pre-issue coordination checks — catching clashes, missing references, and spec conflicts before a drawing set is issued — which directly reduces the RFI volume during construction (an expensive problem for both the firm and the contractor).

The Knowledge module is potentially the most strategically significant feature. By ingesting firm-specific documents, standards, project histories, and institutional knowledge, Avoice creates a searchable, queryable knowledge layer that is specific to each practice — reducing the knowledge loss that occurs when experienced staff leave and enabling new team members to access institutional context more quickly. This is the feature that creates the deepest switching cost, as a firm's Knowledge layer becomes more valuable over time as more data is ingested.

## Key Wedge and Differentiation

The wedge is the combination of drawing comprehension and firm-specific contextual knowledge that generic AI tools cannot replicate without significant customization. A general-purpose AI assistant can draft a specification section, but it cannot verify that the specified product is consistent with what is shown on the drawings, cross-reference the relevant code sections for the specific jurisdiction, or apply the firm's specific quality control standards. Avoice claims to bring all of these capabilities together in a single platform that does not require the firm to engineer prompts or build workflows.

The Harvey analogy in the positioning — "Harvey for Architecture" — is instructive. Harvey succeeded in legal by building AI that understood the specific documents of a legal practice, connected them to each other, and automated the high-repetition document tasks that paralegals and junior associates performed. Avoice is attempting the same in architecture: AI that understands the specific document ecosystem of an architectural practice (drawings, specs, code references, product data sheets) and automates the high-repetition tasks that junior architects and technicians perform. The reference to $300M in active projects managed on the platform is a meaningful signal that the product is in real use in production environments, not just in pilots.

## Customer Profile

The buyer is a principal, managing director, or operations director at an architecture firm ranging from boutique practices of 5 to 20 people to larger firms of 50 to 200 people. In-house design teams at real estate developers, construction companies, and corporate occupiers (healthcare systems, universities) are also a relevant segment. The evaluation criterion is whether Avoice demonstrably reduces the time senior and junior staff spend on document-heavy tasks, which can be measured through timesheet analysis and RFI volume comparison. The stated trust from 250+ practices suggests a broad early customer base across firm sizes.

## Business Model and Pricing

No pricing is disclosed publicly. The most plausible model (inference) is a SaaS subscription priced by firm size (number of users or licensed architects), with potential add-ons for specific modules (e.g., the Knowledge module requiring additional ingestion capacity for large project archives). Enterprise pricing for large firms or in-house corporate design teams likely involves custom agreements. A per-project fee model is possible given that project value varies significantly in architecture (a $50M building project generates substantially different revenue than a $1M residential addition), but subscription is more likely given the software nature of the product.

## Competitive Landscape

The primary competitive landscape includes: legacy specification tools such as SpecLink and MasterSpec (template-based, no AI, no drawing understanding, no cross-document synchronization), project management platforms such as Procore and Newforma (strong on construction administration and RFI tracking, weak on specification automation and AI intelligence), general AI tools such as ChatGPT and Claude (can draft specifications but cannot understand drawings, reference firm-specific standards, or maintain cross-document consistency), and purpose-built AEC AI tools such as Alice Technologies, Hypar, and TestFit (which address specific design optimization problems but not the document-heavy operational workflows that Avoice targets).

No current competitor cleanly addresses the combination of specification automation, drawing QA, knowledge management, and firm-specific contextual AI that Avoice offers. The risk is that Autodesk, which is the dominant platform in AEC software, acquires or builds similar capabilities — but Autodesk has historically moved slowly on intelligence features and its platform is designed around structured BIM data rather than the unstructured document ecosystem that Avoice addresses.

## Expansion Path

The logical expansion path begins with deepening the core modules — specifications and drawing QA — to handle the full breadth of project types and jurisdictions, then expanding the practice management capabilities to become the operational system of record for the entire firm. International expansion into the UK and EU markets (where BIM requirements are embedded in government procurement) is a natural geographic move. A construction administration module — automating the processing of submittals, pay applications, and field reports during the construction phase — would extend Avoice's reach from design to construction delivery.

## What Is Missing from Public Data

No specific revenue figures or ARR data are available. The location of the company is listed as null in the YC profile, which is unusual and limits geographic analysis. The depth of the drawing comprehension capability — whether it handles all major drawing types (structural, MEP, civil) or is currently limited to architectural drawings — is not described. The nature of the founder's relevant background (Chawin's experience working with architects in the coatings business) versus deep architectural practice experience is a question that merits investigation.

## Founder Interview Questions

1. The $300M in active projects on the platform is a strong claim. How many distinct firms does that represent, and what is the average project value and firm size in your current customer base?
2. Walk me through the drawing comprehension capability: what types of drawings does Avoice currently parse reliably, what are the failure modes, and how does the platform handle errors?
3. Specification automation is the most complex workflow you address. How does Avoice handle a major product substitution mid-project — walk me through exactly what happens in the system?
4. The Knowledge module is potentially your highest-switching-cost feature. How long does it take for a firm's Knowledge layer to become substantively useful, and what does that mean for your ability to demonstrate value in a short pilot?
5. How do you handle the liability dimension? If Avoice produces a specification error that results in a construction defect, who is responsible?
6. What is your current annual revenue run-rate and how has it grown over the last six months?
7. You are going after a market dominated by Autodesk. How do you distribute without depending on the Autodesk ecosystem, and how do you handle firms that want Avoice to integrate with Revit?
8. Architecture firms have historically been very slow to adopt new software. What was your unlock for getting 250+ practices onto the platform?
9. What is the highest-value workflow in your product today by revenue impact, and what does that tell you about where to invest engineering resources next?
10. Your co-founder's background is building and engineering rather than architecture practice. How has the team built the domain expertise needed to understand what architects actually need?
