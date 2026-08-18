# Helonic - VC Investment Memo

**Batch:** F25 | **Location:** San Francisco, CA | **Team:** 2 | **Status:** Active
**Tagline:** Automatic Construction Drawing Clash Detection
**Website:** https://helonic.com

---

## 1. Industry Reality and Underlying Pain

Construction rework costs the US industry over 1 billion annually, and a significant fraction traces to a single root cause: coordination errors in construction drawings that go undetected during preconstruction and are discovered only after work is done in the field. When a mechanical duct conflicts with a structural beam, when a door schedule lists a fire-rated door that is not shown on the floor plan, or when a dimension string on one sheet does not match the elevation on another, catching these issues costs days or weeks of engineering time during design review. Catching them in the field costs months of rework, subcontractor disputes, schedule delays, and potentially litigation.

The construction drawing review process has been largely manual for decades. A preconstruction team conducts what is known as a page-turn meeting, where large teams physically or digitally page through hundreds to thousands of drawing sheets, attempting to catch clashes and inconsistencies by eye. These meetings are slow (sometimes spanning multiple days for complex projects), expensive (senior engineers billing 50 to 00 per hour reviewing drawings), and inconsistent (human attention is finite and fatigue-driven).

BIM software from Autodesk and Bentley offers clash detection for projects where 3D models are built. But the majority of construction projects, particularly commercial renovation, tenant improvement, and smaller new construction, work from 2D PDF drawings because 3D BIM modeling is expensive and time-consuming. Helonic detects clashes directly from 2D PDFs - where the market actually lives.

---

## 2. Why This Problem Deserves a Company Now

**PDF-native AI is newly capable.** Analyzing spatial relationships, cross-referencing annotations, and detecting dimensional inconsistencies across hundreds of construction drawing sheets requires multimodal AI that understands both the visual/spatial content and the text/notation content of technical documents. This capability became commercially viable only recently with the maturation of vision-language models.

**The TAM is large and underserved by BIM.** BIM penetration in construction is lower than vendors claim. Large commercial and infrastructure projects use it, but the mid-market (projects ranging from M to 00M in construction value) often works from 2D PDFs throughout. This segment is too large to ignore and too underserved to leave alone.

**Procore and Autodesk have created an integration ecosystem.** The dominance of Procore (project management) and Autodesk Construction Cloud (document management) as the twin infrastructure layers of construction management means that a company with native integrations into both platforms has an embedded distribution channel. Helonic has built both integrations.

**Preconstruction is having its moment.** The construction industry push toward getting it right the first time through preconstruction investment has accelerated as projects have become more complex and skilled labor more scarce. Owners and GCs are increasingly willing to pay for preconstruction software that reduces field problems.

---

## 3. What Customers Did Before

**Manual page-turn meetings** - the dominant workflow. Teams of 3 to 10 people spend 2 to 5 days per project set reviewing drawings sheet by sheet, attempting to catch issues by visual inspection and cross-referencing notes. The process is expensive (estimated at ,000 to 0,000 per project in engineering hours depending on project size) and misses a significant fraction of issues that only become apparent in field context.

**3D BIM clash detection (Navisworks, Revit)** - for projects with 3D models, Autodesk Navisworks provides automated clash detection in 3D space. But this requires full 3D modeling of all disciplines, which represents significant additional cost and is only feasible for large, complex projects. Many mid-market projects skip BIM entirely.

**Outsourcing to coordination consultants** - specialized MEP coordination consultants review drawing sets and produce clash reports manually. Expensive (5,000 to 00,000+ per engagement for complex projects) and still subject to human error.

**Not doing it at all** - a significant portion of the market conducts inadequate review and accepts rework as a cost of doing business. This is the true addressable market segment for Helonic: companies that would do more review if it were faster and cheaper.

---

## 4. Product Mechanics

Helonic core workflow:

**Upload** - users drag-and-drop PDF drawing sets or connect their Procore or Autodesk Construction Cloud project with OAuth. The platform handles drawing sets of any size.

**AI analysis** - Helonic proprietary AI model, trained specifically on construction drawings, reads every sheet and cross-references across 10 issue categories. The model understands what each discipline (architectural, structural, MEP) shows and where elements are located spatially on each page.

**Issue detection and verification** - each flagged issue is verified back against the drawing itself, not just pattern-matched. Findings are ranked by severity and categorized by discipline pairing.

**Collaboration** - detected issues are shared with the project team, who can assign action items and track resolution in real time across drawings and disciplines.

**RFI generation and push** - with one click, issues are converted to formatted RFIs and pushed directly to Procore (as RFIs, observations, or punch items) or Autodesk Construction Cloud (as issues). Helonic places issue clouds at the exact drawing locations and maps issues to the correct responsible party.

**Issue categories detected:** MEP vs Structural clashes, MEP vs MEP conflicts, Architectural vs MEP conflicts, dimensional conflicts, code compliance (IBC, ADA, fire codes, egress), specification mismatches, revision comparison, schedule verification, annotation and callout detection, sheet index validation.

**Claimed scale metrics:** 1M+ pages analyzed, 2M+ issues detected before construction, 00M+ in rework avoided, 90%+ detection accuracy across 10 categories.

---

## 5. Key Wedge and Differentiation

**2D PDF-native AI** - the core technical differentiation is that Helonic works on the documents construction teams actually use (2D PDFs) rather than requiring 3D BIM models. This opens the market to the majority of construction projects that Autodesk Navisworks and BIM-based clash detection cannot serve.

**Construction-specific AI model** - the company emphasizes a proprietary model trained on construction drawings. Domain-specific training on a large corpus of construction drawings produces qualitatively better results than applying a general vision model to the same task. This training corpus is a compounding moat: more projects analyzed means more training data means better model means more customers.

**Integration depth** - native, full-featured integrations with both Procore and Autodesk Construction Cloud mean Helonic fits directly into existing workflows rather than requiring process change. Issues flow from Helonic to the tool the team already uses, with status synchronization in both directions.

**Preconstruction positioning** - by detecting issues before construction starts, Helonic saves 10x the cost compared to field discovery. A single averted rework event typically justifies the entire annual cost of the platform.

**Customer validation:** Swinerton (one of the largest US GCs), Johnson Pace, and Archi Group of Builders are shown as customers on the website, providing third-party credibility for a two-person team at an early stage.

---

## 6. Customer Profile

**Primary buyer:** Preconstruction managers, project engineers, and BIM coordinators at general contractors (GCs) working on commercial construction projects. These are people who currently run page-turn meetings and own the quality of drawing coordination.

**Secondary buyer:** Architects and engineers who want to catch issues before submitting drawing sets for construction, reducing RFI volume and change order risk.

**Company profile:** GCs and design-build firms working on projects in the M to 00M construction value range, large enough to have a real coordination problem but not so large that they have fully-staffed BIM coordination teams running Navisworks on every project.

**Champion profile:** A preconstruction manager who has experienced the pain of a costly field clash personally, someone who will advocate internally for a tool that makes their job more defensible and reduces the project failure modes they personally get blamed for.

**Laggard profile:** Very small GCs (under 0M annual revenue) who do one or two projects per year and accept manual review as the cost of doing business. These are not the priority segment.

---

## 7. Business Model and Pricing

No public pricing is available. Based on the construction tech market and the product value delivery:

**Likely structure: project-based or subscription**

- **Project-based pricing** - per-project fee based on drawing count, square footage, or project value. Aligns cost directly with value delivered. Likely 00 to ,000 per project depending on size, which is easily justified against the 5,000 to 00,000 cost of a manual coordination review.

- **Annual subscription** - flat fee per seat or per organization for unlimited projects within a period. More predictable revenue; better suited for larger GCs running many projects simultaneously.

- **Procore/Autodesk marketplace listing** - distribution through the Procore App Marketplace or Autodesk App Store creates an additional discovery channel.

**Reference pricing anchors:** Procore itself charges 75 to ,500+ per user per year; large GCs spend 0,000 to 00,000/year on Procore. A preconstruction software tool demonstrating clear rework avoidance ROI can command 0,000 to 00,000/year per GC depending on project volume.

---

## 8. Competitive Landscape

**BIM-based clash detection:**
- **Autodesk Navisworks** - the dominant clash detection tool for 3D BIM workflows; does not work on 2D PDFs; requires full BIM model build-out
- **Trimble Connect** - 3D model-based coordination; same limitation

**AI-powered plan review (2D):**
- **Archistar** - Australian company doing AI-based planning and code compliance checking; primarily compliance-focused
- **Reconstruct** - construction progress monitoring; not drawing review
- **Doxel** - AI-powered construction monitoring using 3D scanning; not preconstruction drawing review

**Manual/outsourced alternatives:**
- MEP coordination consultants
- Internal preconstruction teams

**The key insight:** No well-funded, widely-adopted solution does what Helonic does - automated, multi-category issue detection on 2D PDF drawing sets with native Procore/Autodesk integration and RFI generation. The 2D PDF gap is real and Helonic is among the first to address it with a purpose-built AI model.

---

## 9. Expansion Path

**Phase 1 (now):** Penetrate mid-market GCs in the US with commercial construction projects. Lead with clash detection and RFI generation, using Procore/Autodesk integrations as the distribution wedge.

**Phase 2:** Expand product coverage to the full suite of 20+ issue categories already built (code compliance, spec analysis, revision comparison, dimensional verification, ADA checking, etc.), increasing the value captured per project.

**Phase 3:** Move up-market to ENR top 400 GCs - larger firms with higher project volumes and bigger coordination budgets. Enterprise sales motion, dedicated CSM, custom SLAs.

**Phase 4:** Expand to design-side buyers - architects and engineers who want to pre-screen their own drawings before submitting to construction. Different buyer, same product, potentially higher willingness to pay as the risk of design liability is high.

**Phase 5:** International expansion - construction is a global industry; the UK, Australia, Canada, and the UAE are logical next markets given English-language drawings and Procore/Autodesk penetration.

**Platform play:** As Helonic accumulates drawing data across thousands of projects, it builds the training corpus that makes its model continuously better. At sufficient scale, the model performance advantage over a general-purpose competitor becomes a genuine structural moat.

---

## 10. What Is Missing from Public Data

- **Revenue and paying customer count** - website claims trusted by construction teams worldwide and shows three named customer logos, but no ARR or customer count is disclosed
- **Accuracy validation** - 90%+ detection accuracy is a strong claim; the methodology for measuring accuracy (against what ground truth, at what recall/precision trade-off) is not specified
- **Website claimed metrics credibility** - 2M+ issues detected and 00M+ in rework avoided for a two-person team at F25 stage are large numbers; the basis for these figures needs verification
- **Pricing** - no public pricing; understanding price point and willingness to pay is critical
- **Sales cycle** - construction procurement can be long; understanding typical time from first contact to signed contract matters for capital planning
- **Founder backgrounds** - Milind Sagaram lists SpaceX, BMW, and Northrop Grumman, and co-founded Articulate; these are strong credentials but not construction software specific
- **Second founder** - the company data lists one founder; the co-founder reference in Milind bio for Articulate suggests there may be a second co-founder not listed, or the team is actually a solo founder
- **Model training data** - the scale and composition of the proprietary training dataset is a key competitive variable not disclosed

---

## 11. Founder Interview Questions

1. How many paying customers do you have today, and what is your current MRR - and of the named logos on your website (Swinerton, Johnson Pace, Archi Group), are all of them paying customers?
2. Your website claims 2M+ issues detected and 00M+ in rework avoided - can you walk me through the methodology behind these figures? How are you calculating rework savings?
3. You claim 90%+ detection accuracy - how are you measuring this? What is the false positive rate, and how do construction teams respond to false positives in their workflow?
4. What does your model training dataset look like - how many drawing sets, what project types, and how are you sourcing new training data as the platform grows?
5. Autodesk could decide to add AI-powered 2D PDF clash detection to Navisworks or Construction Cloud natively - how do you think about that risk, and what would you need to build in the next 12 months to be defensible against that scenario?
6. What is a typical sales cycle length from first contact to signed contract for a mid-market GC, and who in the GC organization is signing the check?
7. Milind, your background is SpaceX, BMW, and Northrop Grumman - have you worked inside a general contractor or construction project team, and how are you building the domain expertise in construction workflows that enterprise GC customers will demand?
8. What is your pricing model today, and what has the price discovery process looked like - where did customers push back, and where were they willing to pay more than you expected?
9. What is the one issue category where your AI currently performs worst, and what is the plan to improve it?
10. The construction industry is notoriously slow to adopt new software - what has worked for you in overcoming that resistance, and what type of first customer event (a project outcome, a specific user, a referral) creates the most reliable word-of-mouth expansion?
