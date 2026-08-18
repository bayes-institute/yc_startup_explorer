# Ossus -- Investment Memo

**Batch:** W26 | **Stage:** Early | **Location:** San Francisco, CA
**Tagline:** Intelligence for cultural institutions
**Website:** https://www.ossus.com

---

## 1. Industry Reality and Underlying Pain

Public and school libraries are among the most resource-constrained institutions in civil society. The average public library branch runs on a tight municipal budget with a small permanent staff and a mandate to serve an entire community -- cataloging collections, managing circulation, acquiring new materials, writing grant applications, and doing programming for patrons, all simultaneously. The software they run on -- Integrated Library Systems (ILS) -- has not meaningfully changed in decades. The dominant vendors (Ex Libris, Innovative Interfaces, Koha, Follett Destiny for schools) offer functional but deeply unsexy products designed for an era of physical card catalogs, not modern software expectations.

The operational burden on librarians is severe and misallocated. Physical inventory -- knowing what is actually on the shelf, where it is, and whether the records match reality -- is a recurring time sink. A single inventory cycle for a mid-sized library can take weeks of manual scanning. Grant writing, a critical funding mechanism for public libraries, requires researching eligible grants, tracking deadlines, and preparing detailed applications -- all typically done by a librarian who did not go to library school to become a grants specialist. Book purchasing involves comparing quotes across multiple vendors, accounting for MARC record availability, processing fees, and price -- a calculation that is routinely done poorly because the tools do not support it.

---

## 2. Why This Problem Deserves a Company Now

Three forces make this moment different:

**AI can now handle the specific tasks librarians hate most.** Spine-reading for inventory (taking a picture of a shelf and automatically identifying books), grant matching and drafting, vendor comparison for book orders -- these are tasks that large language and vision models handle well. They are document-heavy, pattern-matching-intensive, and have clear right answers that can be validated.

**The ILS market is ripe for disruption.** Existing vendors are mostly private equity-owned or stagnant. Their products are expensive for small libraries, technically dated, and deeply unloved. A modern, AI-native ILS that costs less and does more is an obvious wedge.

**Libraries are entering a period of budget pressure and advocacy scrutiny.** Demonstrating efficiency and community impact is increasingly important for libraries defending their budgets to municipal governments. A platform that can show hours saved, grants won, and patron outcomes is a competitive advantage for the library itself.

The company launched initially as Librar Labs before rebranding to Ossus, suggesting early iteration on positioning.

---

## 3. What Customers Did Before

Libraries have been managing their core operations with legacy tools for decades:

- **Legacy ILS vendors (Ex Libris Alma/Polaris, Innovative Sierra, Koha, Follett Destiny):** Functional but dated. Koha is open-source and widely deployed in smaller libraries because commercial options are expensive. None have meaningful AI-powered workflow automation.
- **Manual inventory:** Walking the stacks with a barcode scanner, one book at a time, reconciling against the catalog in a process that takes weeks per cycle. Many libraries do not do formal inventory annually because it is too time-consuming.
- **Spreadsheet-based vendor comparison:** Librarians manually request quotes from Baker and Taylor, Ingram, Amazon, and others, then compare in Excel, often missing the MARC record quality and processing fee components that significantly affect total cost.
- **Manual grant research:** Librarians search grant databases manually, track deadlines in calendars, and write applications from scratch each cycle.
- **Reference interviews:** The primary tool for patron discovery remains a conversation with a knowledgeable librarian -- which works beautifully but does not scale to every patron interaction.

## 4. Product Mechanics

Ossus is building an AI-native OS for libraries, organized around two products on one foundation:

**Ossus (public libraries):** The complete ILS for a public library -- catalog, circulation, and a patron discovery experience. The core system replaces the traditional ILS while adding AI-powered workflow automation.

**Librar (school libraries):** The Ossus product configured for school libraries, with particular attention to quick setup (from a phone) and simplicity for school librarians who often have minimal technical support.

**AI Add-ons (available across plans):**
- **AI-assisted Inventory:** Take a picture of up to 30 books on a shelf and AI automatically identifies them by reading spines, doing inventory and identifying misplaced books simultaneously. Claims to save 80 percent of time spent on inventory.
- **Vendor Comparison Agent:** Drop in a purchase list and the agent splits it across vendors (Baker and Taylor, Ingram, etc.), weighing book price, MARC record quality, processing fees, and more. Claims to save 5-10 percent on all book orders.
- **Grant Agent:** Scans thousands of sources to find every grant the library qualifies for, tracks deadlines, and drafts each application from what it already knows about the collection and community.

**Privacy and data design:** Ossus explicitly reads catalog metadata -- spines and records -- never borrower history. No training on customer data, no selling data. This is a deliberate architectural choice suited to libraries strong patron privacy norms (governed by state library confidentiality laws and the ALA Library Bill of Rights).

---

## 5. Key Wedge and Differentiation

The wedge is an AI-native ILS built for the workflows where libraries have the most pain: inventory, purchasing, and grant writing.

Legacy ILS vendors are vulnerable on two dimensions: product quality and workflow intelligence. Their products are functional but require significant manual work for the tasks Ossus automates. No existing ILS vendor has AI-powered spine reading, vendor comparison, or grant discovery.

Key differentiators:
- **AI-first workflow automation:** The specific add-ons address real, daily pain points with measurable ROI. A library that saves 80 percent of inventory time and 5-10 percent on purchasing has a clear budget justification for switching.
- **Privacy by architecture:** Libraries are exceptionally privacy-sensitive institutions. The design choice to never access borrower records -- only catalog metadata -- is a genuine product constraint that aligns with library values and legal requirements.
- **School library vertical (Librar):** School libraries are a distinct market with their own procurement dynamics and simpler operational requirements. A phone-first setup experience designed for resource-constrained school librarians is a real differentiator.
- **Built for the long term:** The positioning around civic infrastructure signals awareness of the institutional trust dynamics in library software procurement.

## 6. Customer Profile

**Primary:** Public library branches and systems, particularly mid-sized systems (one main branch plus 1-5 branches) that are too large for pen-and-paper operations but too small to have a dedicated IT department or budget for enterprise software. Municipal library directors and head librarians are the buyers.

**Secondary:** School libraries and school library networks. School librarians are often single-person operations with no technical support. Follett Destiny is the dominant incumbent -- unloved, expensive, and not AI-powered.

**Geographic focus:** The US is the natural starting market given the density of public and school libraries (approximately 17,000 public libraries and 100,000 school libraries).

**Buying dynamics:** Library software procurement is often controlled by a consortium or a state library agency that negotiates group pricing. Getting onto a state library consortium approved vendor list is a significant distribution lever.

---

## 7. Business Model and Pricing

Ossus does not publish pricing publicly. The likely model, based on industry standards for library software, is an annual subscription per library or per branch, priced by institution size (typically measured in collection size or annual circulation count). Small public libraries might pay ,000-0,000 annually; larger systems significantly more. The AI workflow agents (inventory, vendor comparison, grant agent) likely priced as add-ons to the base platform. Library software contracts tend to be sticky once implemented -- migrating an ILS involves complex data migration of catalog records, patron records, and circulation history. Low churn once established.

---

## 8. Competitive Landscape

**Traditional ILS vendors:**
- **Ex Libris (Alma, Polaris):** Owned by Clarivate, dominant in academic and larger public libraries. Expensive, complex, not AI-native.
- **Innovative Interfaces (Sierra, Polaris):** Major public library ILS vendor, acquired by ProQuest (now Clarivate). Similar profile to Ex Libris.
- **Koha:** Open-source ILS, widely deployed in smaller public libraries that cannot afford commercial systems. Free to use but requires technical expertise to maintain. No AI features.
- **Follett Destiny:** Dominant in school libraries. Functional but dated, expensive, and deeply unloved by school librarians.

No direct AI-native ILS competitor has launched at scale. The space is ripe for disruption precisely because the incumbents are slow-moving.

Adjacent tools like BiblioCommons (patron-facing discovery layer) and OverDrive/Libby (digital lending) are complementary, not competitive.

---

## 9. Expansion Path

**Stage 1 (current):** Land initial public and school library customers, prove the AI workflow automation ROI with inventory, vendor comparison, and grant agent add-ons, build the core ILS reliability needed for mission-critical operations.

**Stage 2:** Pursue state library consortium partnerships to get Ossus on approved vendor lists, which dramatically lowers individual library sales friction.

**Stage 3:** Expand internationally. The UK, Canada, and Australia have comparable library systems with similar procurement dynamics. Catalog standard localization is the primary technical hurdle.

**Adjacent institutions:** The company tagline is intelligence for cultural institutions -- libraries are the first product, but the platform logic applies to archives, museums, and historical societies that manage physical and digital collections.

**Long-term data asset:** With catalog metadata from hundreds of libraries, Ossus could build recommendation and discovery models that become proprietary assets -- better patron discovery, better collection development recommendations, better grant matching over time.

## 10. What Is Missing from Public Data

- **Revenue and library count:** No disclosed ARR or library customer names. Company launched as Librar Labs and rebranded to Ossus, suggesting early iteration that may indicate limited initial traction with original positioning.
- **ILS functionality depth:** A full ILS requires circulation management, MARC record support, OPAC, acquisitions, and serials management at a minimum. How complete is the current implementation?
- **Inventory AI accuracy in practice:** The claim of identifying up to 30 books per photo by reading spines is compelling but depends heavily on shelf conditions (lighting, shelving angle, spine legibility). Real-world accuracy rate is critical.
- **Grant agent outcomes:** Has any Ossus library customer won a grant through the agent? Grant writing is the most complex of the three agent capabilities and the hardest to validate.
- **Team background in library science:** Founder bios do not mention library industry experience. The tagline mentions being backed by engineers from OpenAI, Scale, and Palantir. Library procurement requires trust from a community deeply skeptical of technology vendors.
- **Consortium relationships:** Whether Ossus has engaged with any state library agencies or consortia is unknown and would be significant for distribution.

---

## 11. Founder Interview Questions

1. How many libraries are currently using Ossus in any capacity -- paid, pilot, or free -- and what does the operational experience look like? Are any libraries using it as their primary ILS rather than alongside an existing system?

2. The spine-reading inventory feature claims 80 percent time savings. What are the accuracy rates in real library conditions -- varied lighting, spine wear, books at angles -- and how does the system handle errors?

3. Library procurement is driven by trust and community relationships. You are a technology startup with no stated library science background. How are you building credibility with library directors and getting onto approved vendor lists?

4. A full ILS needs to handle MARC21 records, Z39.50 protocol for catalog sharing, circulation with holds and renewals, and integration with OverDrive for digital lending. Which of these core ILS functions are live today versus on the roadmap?

5. The company launched as Librar Labs and rebranded to Ossus. What did you learn from the initial positioning that led to the rebrand, and did any library customers come along through the transition?

6. State library consortium agreements are the fastest distribution channel for library software. Have you had conversations with any state library agencies, and what would it take to get on an approved vendor list?

7. Libraries have very strong patron privacy norms backed by state law. How have you architected the system to ensure that patron borrowing data is never accessible to the AI components, and have you had a library attorney review your data handling practices?

8. The grant agent is the most complex capability -- grant requirements are detailed, deadlines are strict, and a poorly drafted application reflects badly on the library. What does the grant agent output look like, and how much librarian review and editing is required before submission?

9. You mention being backed by engineers from OpenAI, Scale, and Palantir. Are these angel investors, advisors, or team members? If investors, at what check size?

10. The long-term vision is intelligence for cultural institutions beyond libraries -- archives, museums, historical societies. What is the right sequencing: go deep in libraries first and expand later, or explore adjacent institutional types in parallel to test where product-market fit is strongest?
