# Investment Memo: Resolve (YC W15)

**Company:** Resolve
**Website:** https://www.resolvebim.com
**Batch:** W15 (Winter 2015)
**Stage:** Growth (11+ years operating; funding history not public)
**Team Size:** 10
**Location:** New York City, NY
**Founders:** Angel Alonso Say (CEO), Russell Varriale (COO)
**Industries:** Construction, Virtual Reality, AI, Collaboration, Design Tools

---

## 1. Industry Reality and Underlying Pain

Construction is the world's largest industry by employment and one of the least productive. The average large construction project (above $1 billion in value) runs 20% over budget and 80% over schedule. The primary driver is rework -- physical work that must be torn out and rebuilt because what was installed in the field conflicts with other systems or deviates from design intent. Industry estimates put rework at 5-9% of total project cost, translating to tens of millions of dollars on large infrastructure projects.

The mechanism of failure is a coordination gap. Modern construction relies on BIM (Building Information Modeling) -- detailed 3D digital representations of every system in a building. BIM contains the information needed to catch conflicts before steel is bent or concrete is poured. But BIM is locked in expensive, specialized desktop software (Navisworks, Autodesk Revit) that requires years of training to navigate. The field superintendent, the MEP subcontractor, the owner's representative -- none of them can open or meaningfully review the BIM model without specialist training. Coordination happens in weekly clash-detection meetings where a BIM manager projects the model on a screen and walks through it section by section.

In mission-critical construction -- data centers, pharmaceutical manufacturing plants, semiconductor fabs -- this coordination failure is disproportionately expensive. A single rework event in a 100MW data center can cost $500,000 to $5 million in direct costs plus weeks of schedule delay on a facility generating $10-50M per month once online.

---

## 2. Why This Problem Deserves a Company Now

**Data center construction is the fastest-growing infrastructure segment globally.** AI infrastructure demand is driving hyperscaler and colocation providers to commit to 50-200MW facilities on accelerated timelines. These projects are among the most mechanically complex buildings ever constructed, and the cost of delays is measured in tens of millions per month.

**VR hardware has crossed the price threshold for job site use.** The Meta Quest 3 at $499 puts full-room-scale VR within the capital budget of any subcontractor on a large project. Resolve's ability to put field personnel inside a full-scale 3D model of the mechanical room they will build -- and have them identify access conflicts before installation -- was not feasible at commercial scale before 2021.

**AI has reached the point where spatial navigation of BIM is conversational.** Historically, finding a specific piece of equipment in a large BIM model required knowing naming conventions and layer structures. AI-driven spatial assistants can now respond to natural language queries and navigate directly to relevant model elements, making BIM accessible to non-specialists.

**Autodesk's acquisition of IrisVR (2022) validated the market** -- a major incumbent buying a VR-for-construction startup confirms the category is real and commercially important.

---

## 3. What Customers Did Before

**Weekly clash detection meetings.** The BIM manager would run automated clash detection in Navisworks and present conflicts on a projector screen. Engineers would debate each clash, assign resolution responsibilities, and the BIM manager would track them in a spreadsheet. This process was slow, required physical co-location, and relied entirely on the BIM manager's expertise.

**2D plan review.** Field personnel reviewed 2D drawings -- paper or PDF -- on job sites. When a field conflict appeared, they would generate an RFI that could take 5-15 days to resolve through the design team chain. Rework caught in the field costs 10-100x more than rework caught in design review.

**Fragmented issue tracking.** Issues discovered during design coordination were tracked in spreadsheets, Procore RFIs, email chains, and PowerPoint decks. No single system connected the 3D model element to the issue status.

---

## 4. Product Mechanics

Resolve provides a unified platform for BIM review that dramatically lowers the technical barrier to accessing and coordinating on 3D models:

**Web and iPad access.** Any project stakeholder can open the BIM model in a standard browser or on an iPad without installing specialized software. Navigation is intuitive, reducing the BIM skill barrier from years to minutes.

**Immersive VR reviews.** Using Meta Quest headsets, teams can step inside a 1:1 scale virtual representation of the space they will build. A mechanical engineer can immediately identify whether a maintenance access route is blocked, whether ceiling heights are adequate for pipe runs, and whether there is room to swing a wrench at every union. These issues are categorically easier to spot in VR than in 2D.

**Real-time collaboration.** Multiple users can be present in the same VR or web session simultaneously -- a New York engineer and a Los Angeles subcontractor can stand in the same virtual room, annotate the same model element, and create a tracked issue in real time.

**AI Spatial Assistant.** Natural language queries ("find the fire suppression riser on level 4") are interpreted and executed without requiring the user to understand BIM layer conventions. This democratizes model access to owner's representatives, facility managers, and field supervisors.

**Issue tracking.** Issues are created, assigned, and resolved within Resolve, linked to the specific BIM elements they affect, enabling post-project forensics and warranty documentation.

**Integration ecosystem.** Autodesk Construction Cloud, BIM 360, Procore, Navisworks, Newforma, and Revizto are all supported.

**Scale evidence:** Resolve has been used to deliver over 6GW of data center capacity globally, with confirmed deployments in pharma, water treatment, and healthcare in addition to data centers.

---

## 5. Key Wedge and Differentiation

Resolve's core wedge is **accessibility** -- making BIM usable by the full project team, not just BIM specialists. This is a fundamentally different value proposition than clash detection software (which requires a BIM expert) or document management systems (which do not engage with the 3D model at all).

The 6GW+ of data center capacity delivered on Resolve is the most important commercial differentiator. Data center construction is a reference-driven market -- a GC choosing technology for a new 200MW campus will call peers to ask what they use. Resolve's track record with hyperscalers and colocation operators creates a reference customer moat that is difficult to replicate.

The multi-modal approach (web + iPad + VR + AI in a single platform) is structurally differentiated. Competitors tend to specialize in one modality. Resolve's integration of all four removes the workflow fragmentation that arises from using four separate tools.

---

## 6. Customer Profile

**Primary buyers:**
- General contractors (GCs) on large infrastructure projects (data centers, pharma plants, healthcare facilities) -- specifically their VDC managers, BIM managers, and Project Managers
- MEP subcontractors on the same projects -- the trade most affected by coordination failures in dense mechanical spaces
- Owner's representatives and project management firms -- who need model access without BIM expertise

**Project profile:** Project values typically $50M to multi-billion. Data center projects of 20-500MW are the sweet spot. Individual deployments likely track project timelines (18-36 months) though portfolio relationships with large GCs create multi-year recurring revenue.

---

## 7. Business Model and Pricing

Not publicly disclosed. Based on the product profile and comparable construction technology companies, likely structures include per-project licensing, seat-based SaaS, or portfolio licensing for enterprise GC firms. Mission-critical infrastructure buyers are not price-sensitive; they are outcome-sensitive. The avoided cost of a single rework event (potentially $500K-$5M) makes software pricing in the $50K-$500K per project range trivially justifiable if the product demonstrably prevents issues.

---

## 8. Competitive Landscape

| Competitor | Type | Differentiation vs. Resolve |
|---|---|---|
| Autodesk Construction Cloud | Incumbent platform | Broader feature set; less accessible; acquired IrisVR (VR competitor) |
| Procore | Incumbent platform | Strong in project management; limited in BIM coordination and VR |
| Revizto | BIM coordination | Strong in issue tracking; less VR-focused |
| Trimble/SketchUp | BIM modeling | More modeling-focused; less coordination workflow |
| IrisVR (acquired by Autodesk) | VR review | Now being integrated into ACC; validates market |

The most important competitive dynamic is Autodesk's acquisition of IrisVR and ongoing development of VR and AI features in Autodesk Construction Cloud. Autodesk has the distribution (used on virtually every large construction project globally) and now VR capabilities. The risk is that Autodesk ships "good enough" VR + AI review within ACC, reducing the motivation for GCs to add a separate platform.

---

## 9. Expansion Path

**Near-term:**
- Expand from data centers into semiconductor fabs and LNG terminals -- similarly dense mechanical systems with extreme rework costs
- AI-driven proactive issue detection -- moving from passive navigation to proactively surfacing likely problems based on spatial analysis and historical project data

**Medium-term:**
- Digital twin integration -- post-construction, Resolve's models can feed facilities management systems, creating recurring maintenance value beyond the construction phase
- International expansion -- European and Asian data center construction booms create geographic expansion opportunities

**Long-term:**
- Proprietary construction knowledge base -- millions of reviewed BIM models create a training dataset for construction-specific AI models
- Owner-side platform -- hyperscaler operators who build repeatedly could use Resolve as the standard coordination layer across all their development projects globally

---

## 10. What Is Missing from Public Data

**Team size is the most anomalous data point.** Resolve was founded in 2014, participated in YC W15 (over 11 years ago), and operates in a sector (data center construction) experiencing explosive growth. Yet the team is only 10 people. This either reflects a capital-efficient, high-margin model or indicates growth has been slower than the data center narrative implies.

**Funding history is unknown.** No Crunchbase profile linked, no public funding announcements beyond YC. Understanding whether the company is bootstrapped, angel-funded, or venture-backed is critical context.

**Revenue and ARR are not disclosed.** The 6GW figure is a useful proxy for market penetration in data centers but does not translate directly into revenue without knowing deal structure and pricing.

**Customer concentration risk.** If 6GW of data centers were delivered primarily through two or three hyperscaler project pipelines and a handful of GC relationships, the customer concentration risk is significant.

**Autodesk relationship dynamics.** Resolve integrates with Autodesk Construction Cloud but as Autodesk builds more native VR and AI features, the partnership could turn adversarial.

---

## 11. Founder Interview Questions

1. Resolve was founded in 2014 and you are still a 10-person team 11 years later. Walk me through the growth journey -- where did the business plateau, what changed when data center construction became the dominant use case, and what does the current growth rate look like?

2. What is your current ARR, and what was the year-over-year growth rate in each of the last three years?

3. The "6GW of data centers delivered" figure is compelling -- how many distinct GC or subcontractor organizations contributed to that total, and does one or two relationships account for the majority of that capacity?

4. How does Autodesk's acquisition of IrisVR change your competitive strategy? Have you seen Autodesk become more aggressive in VR reviews since 2022, and do you anticipate they will begin bundling VR capability into ACC in a way that undercuts your value proposition?

5. Describe the AI Spatial Assistant's technical underpinnings -- is it performing true spatial reasoning over BIM geometry, or is it primarily natural language query against BIM metadata? What is the current accuracy rate on user queries?

6. What is your pricing model -- per project, per seat, or enterprise license -- and what is your average contract value? How do these economics change between a single-project customer and a portfolio relationship with a hyperscaler owner?

7. You have a team of 10. What is the allocation between engineering, sales, and customer success? How do you sell -- inbound from reference accounts, or active outbound?

8. The construction industry is known for slow technology adoption. Do you have data on what percentage of projects where Resolve is used actually have the full project team actively using the platform, versus one-off VR demos?

9. What would a strategic outcome look like for Resolve -- building toward an independent public company, or a position attractive to Autodesk, Trimble, or Procore for acquisition?

10. Post-construction, do any of your data center customers continue to use Resolve for facilities management? If so, what percentage of your revenue comes from post-construction use versus active project use?
