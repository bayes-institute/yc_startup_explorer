# Torus — Investment Memo

**Batch:** YC S26
**Stage:** Pre-seed / Seed
**Location:** San Francisco, CA
**Team Size:** 5
**Tagline:** Legora for physical engineering firms

---

## 1. Industry Reality and Underlying Pain

Capital projects — data centers, refineries, LNG terminals, power plants, pipelines, chemical processing facilities — are among the most document-intensive endeavors in the global economy. A mid-scale industrial facility generates tens of thousands of engineering documents: piping and instrumentation diagrams (P&IDs), heat and mass balances (HMBs), equipment datasheets, instrument specifications, material selection reports, process flow diagrams, vendor data packages, and procurement transmittals. These documents are interdependent: a pressure rating on a datasheet must match what the P&ID specifies, which must align with what the material selection report mandated, which the equipment procurement package must confirm.

The engineering, procurement, and construction (EPC) industry is a massive global market ($10T+ in annual capital project spend) that operates on project timelines measured in years and cost overruns measured in billions. A substantial fraction of those overruns trace directly to document inconsistency errors, miscommunication between engineering disciplines, late procurement decisions driven by data gaps, and rework orders that surface late in construction. McKinsey research has consistently found that 98% of large infrastructure projects exceed budget, with schedule delays averaging 20 months.

The tools engineering firms use to manage these documents are essentially file repositories with metadata — SharePoint, Aconex, ProjectWise, SmartPlant. They are searchable archives, not intelligent systems. They cannot cross-reference parameters across documents, detect conflicts proactively, draft deliverables, or track decisions and action items across email and Teams threads. The gap between what the document management software does and what the engineering judgment layer does is filled entirely by human engineers at enormous cost.

---

## 2. Why This Problem Deserves a Company Now

Three forces make 2026 the right moment.

First, the Western reindustrialization wave has created urgent demand. Data center buildout driven by AI infrastructure, energy transition infrastructure (grid upgrades, battery storage, hydrogen, SMRs), and domestic manufacturing reshoring (semiconductors, pharmaceuticals, defense supply chains) represent the largest capital project pipeline in a generation. Engineering firms are capacity-constrained: they cannot hire fast enough to keep up with project volume, making AI leverage on existing engineers economically compelling in a way it was not in a slower market.

Second, large language models have finally reached the capability threshold to handle engineering document reasoning. P&IDs, HMBs, and spec sheets are structured technical documents with defined vocabularies, parameter relationships, and consistency rules. The combination of document ingestion, multi-document cross-referencing, and domain-constrained generation that frontier LLMs now support makes it possible to build an agent that genuinely understands engineering project context.

Third, the software category of AI for professional services has now been validated at scale. Legora, Harvey, and similar companies have demonstrated that vertically-specific AI agents for document-intensive professional workflows can command enterprise pricing and achieve rapid adoption in conservative professional services firms. Engineering firms are comparably document-intensive and comparably behind on AI adoption.

---

## 3. What Customers Did Before

Engineering project managers currently manage document consistency manually or not at all.

Periodic document transmittal packages are sent between engineering disciplines at defined review gates (typically 30/60/90% design completion). Each gate generates a comment resolution cycle where reviewers mark up documents and engineers respond. This process is sequential, slow, and catches errors only at review intervals — not continuously.

Dedicated document control teams manage file versioning, transmittal logs, and document status matrices in spreadsheet-based registers. These teams track what has been issued but perform no intelligent cross-referencing.

Discipline leads hold contextual knowledge of their domain and rely on meetings and emails to align with adjacent disciplines. This knowledge lives in email threads and meeting notes, is not systematically captured, and walks out the door when engineers change projects.

Vendor data management is handled through manual review of equipment packages against project specifications, often performed by junior engineers whose errors may not surface until construction.

The consequence is that a meaningful fraction of engineering rework — estimated at 5-15% of project labor costs by industry studies — results from inconsistencies that were present in documents but not caught until downstream.

---

## 4. Product Mechanics

Torus is positioned as an engineering intelligence layer that sits on top of project documents and communication channels.

**Document intelligence**: Torus ingests the full project document set — specs, drawings, datasheets, P&IDs — and cross-references parameters across all documents simultaneously. It performs over 50 categories of consistency checks, flagging conflicts proactively rather than waiting for review cycles.

**Proactive anomaly detection**: Rather than answering questions reactively, Torus surfaces problems engineers have not explicitly looked for — detecting implicit inconsistencies across the document graph.

**Deliverable drafting**: Torus can draft procurement approval documents based on patterns from prior approvals in the project, transmittals in the firm’s standard format, and RFIs that cite the relevant specifications. This is a significant productivity lever as drafting these documents is time-consuming and formulaic.

**Workflow tracking via communication integration**: Torus can be CC’d on email or added to Microsoft Teams threads. It tracks decisions, action items, deadlines, and approvals across all parties, drafts follow-up messages for stalled items, and maintains full provenance on every output.

**Deployment options**: Torus Managed (isolated tenant in Torus’s hardened cloud) and Sovereign (everything runs in the customer’s own network). The sovereign option is critical for defense, energy, and infrastructure customers with strict data sovereignty requirements. SOC 2 Type 1 and 2 in progress.

The go-to-market motion — send 5-6 documents from a current project and Torus will show you what it finds in 15 minutes — is a compelling proof-of-value approach that lowers adoption friction.

---

## 5. Key Wedge and Differentiation

The primary wedge is domain specificity for physical engineering projects. Engineering document AI is distinct from legal or financial document AI: P&IDs have spatial semantics, HMBs have thermodynamic relationships, equipment specs have mechanical interdependencies. A system trained on these relationships can catch a class of errors that a generic document AI cannot.

The proactive anomaly detection capability is the key product differentiator versus existing document management tools. Passive repositories (Aconex, SharePoint) require human judgment to identify problems. Active intelligence that flags issues before they become rework orders is a fundamentally different value proposition — one whose ROI can be measured in rework cost avoidance.

The sovereign deployment option is a structural competitive advantage for enterprise sales. In capital project engineering, especially in defense, energy, and critical infrastructure, data cannot leave the customer’s network. Competitors who can only offer cloud-hosted solutions cannot address this segment.

Marcus Lima’s background as the builder of the world’s most cost-effective DAC plant (Heimdal, backed by Sam Altman) and leader of $100M+ capital projects is unusually credible for this domain. He is not an outsider applying software principles to engineering — he is a former engineering buyer who understands exactly where the pain lives and what procurement cycles look like.

---

## 6. Customer Profile

Primary buyers: Directors of Engineering, Project Directors, and Chief Engineers at EPC firms (Bechtel, Fluor, Technip Energies, Wood, Jacobs, AECOM). Secondary buyers: Project owners (energy companies, data center operators, utilities) who want better visibility into their EPC contractors’ work.

Daily users are document control engineers, lead process engineers, project engineers, and procurement engineers who currently spend meaningful fractions of their time on manual consistency checking and document drafting.

Current early customers are described as multiple Fortune 500 companies building data centers and critical energy installations. This is the most economically urgent segment: hyperscaler data center programs have billions at stake and are racing against aggressive delivery timelines.

Firm size targeting is likely mid-to-large EPCs and owner-operators with multi-year, multi-hundred-million-dollar project portfolios where the ROI from a $100K-$500K annual software spend is trivially justified against even a 1% rework reduction.

---

## 7. Business Model and Pricing

No pricing is published. The likely model, based on analogous legal AI companies:

**Project-based pricing**: Annual or per-project licenses tied to project scope or document volume. An EPC firm running a $500M project would pay for a project-scoped license (e.g., $50K-$200K) for Torus access across that project’s team. This scales naturally with project value.

**Enterprise seat licenses**: Annual per-seat subscriptions for engineering firms who want Torus available across all projects, similar to how ProjectWise or Aconex is licensed firm-wide.

The reference comparables are legal AI (Harvey, Legora: typically $25K-$200K per year per firm at early stage, scaling to millions for large firm deployments). Engineering firms are not traditionally high SaaS spenders, but capital project stakes are large enough to justify enterprise pricing.

The sovereign deployment option enables premium pricing for security-sensitive customers — similar to how Palantir captures premium from government and regulated enterprise.

---

## 8. Competitive Landscape

**Document management platforms:**
- Hexagon PPM (SmartPlant): Deep process/plant design document management, poor AI intelligence layer
- AVEVA Engineering: Integrated EPC document ecosystem, no proactive intelligence
- Oracle Aconex: Market leader in project document control, no AI anomaly detection
- Autodesk Construction Cloud: Strong in construction document management, weak in EPC engineering phase

**Adjacent AI startups:**
- No clear direct AI competitor specifically targeting EPC document intelligence with engineering parameter cross-referencing capability Torus describes

**Big tech/consultancy AI tools:**
- Microsoft Copilot for SharePoint/Teams: General-purpose, not P&ID or HMB aware
- Bentley Systems and Hexagon are investing in AI embedded in authoring tools, not cross-project intelligence layers

Torus appears to have limited direct competition in the specific EPC engineering intelligence niche. The risk is that AVEVA, Hexagon, or Oracle builds this capability, but each has historically been slow to add genuine intelligence beyond search.

---

## 9. Expansion Path

Near term: Prove ROI on data center and energy project deployments with Fortune 500 customers. Develop the sovereign deployment option to close security-sensitive accounts. Build the 50+ consistency check library deep enough to cover the majority of common cross-discipline errors.

Medium term: Expand from engineering phase into procurement phase (vendor data review, purchase order review against specs) and construction phase (field change order review, as-built documentation verification). Each phase is a separate large contract within the same customer relationship.

Longer term: Become the operating system for capital project intelligence. If Torus tracks every document, decision, and communication on a project from FEED through construction, it holds an unprecedented dataset of project execution patterns that could enable predictive risk analytics, schedule forecasting, and benchmarking services — a data business built on top of the software business.

International expansion into European and Middle Eastern EPC markets (BP, Shell, TotalEnergies, Saudi Aramco) represents large incremental TAM.

---

## 10. What Is Missing from Public Data

- No revenue or ARR data
- No specifics on which 50+ consistency check categories are implemented and how false positive rates are managed
- No detail on how Torus handles P&ID interpretation — P&IDs are graphical/spatial documents requiring OCR plus symbol recognition, not just text parsing
- No information on whether the product integrates with existing EPC document management platforms (Aconex, AVEVA, SharePoint) or requires document re-upload
- No published results from Fortune 500 pilots (rework hours avoided, issues detected per project, user adoption)
- No clarity on whether the model is fine-tuned on EPC domain data or built on top of general frontier models with prompt engineering and retrieval
- Competitive moat against AVEVA or Hexagon building similar capabilities in their own platforms is not articulated
- Rahul Thayil’s specific ML architecture choices are not described in public materials

---

## 11. Founder Interview Questions

1. P&IDs are graphical documents with symbols, lines, and spatial relationships — not just text. How does Torus interpret P&IDs today: pure text extraction from associated databooks, OCR plus symbol recognition, or integration with the authoring tool (AVEVA P&ID, SmartPlant)? What is the actual accuracy on a real project P&ID set?

2. You describe 50+ categories of consistency checks. Can you walk through 5-10 examples of the most impactful checks — what parameter is being compared between which document types — and what error rate those checks catch in practice on pilot project data?

3. In the Fortune 500 data center and energy pilots, what measurable outcomes have you documented — issues detected per project, estimated rework avoided, engineering hours saved — and are any customers willing to serve as references?

4. EPC firms have existing document management platforms (Aconex, AVEVA, ProjectWise) with years of embedded workflow. Does Torus replace or integrate with those systems, and what does deployment look like for a firm already running a large project on one of those platforms?

5. Marcus’s background gives exceptional credibility with EPC project executives. What does the sales cycle look like — how long from initial contact to signed contract, who needs to sign off, and what procurement hoops do Fortune 500 customers require before deploying an AI system on active capital projects?

6. The sovereign deployment option is a key differentiator. What does a sovereign deployment technically require from the customer’s IT team, and have you completed a sovereign deployment with any customer yet?

7. Your tagline is Legora for physical engineering firms — Legora is workflow plus AI for legal. What is the Torus workflow layer beyond AI answers: does it replace the document transmittal and review workflow, or sit alongside existing document control systems?

8. How do you handle the cold-start problem: a new project has no documents yet, a mid-project customer has thousands of documents in inconsistent states from before Torus was deployed. What does onboarding look like for each case?

9. The team is 5 people working with multiple Fortune 500 companies simultaneously. What is the ratio of engineering to sales/implementation effort, and what does your hiring plan look like to scale customer delivery without becoming a professional services firm?

10. If AVEVA or Hexagon announced tomorrow they were building a Torus-equivalent natively into their document management platforms, what would your response be — and what would they be missing that you would still own?
