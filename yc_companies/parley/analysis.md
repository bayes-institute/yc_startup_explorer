# Investment Memo: Parley
**YC Batch:** S24 | **Stage:** Seed | **Location:** San Francisco, CA | **Team Size:** 3
**Sector:** Legal Tech / AI / Immigration | **Founders:** Philip Smart, Ian Edwards, Jackson Perry

---

## 1. Industry Reality and Underlying Pain

Immigration law is one of the most document-intensive, writing-heavy practice areas in legal services. A single work visa application (H-1B, O-1, EB-1) or employment-based green card (EB-2 NIW, PERM) requires an immigration attorney to read hundreds of pages of supporting evidence -- academic papers, recommendation letters, job descriptions, pay stubs, employer support letters -- synthesize that evidence into a coherent legal narrative, and produce a petition package with supporting brief that can run 50-100 pages. This process takes 20+ hours per application for an experienced attorney.

Immigration law firms operate on flat-fee pricing models where the fee is set at engagement and does not scale with the time spent. This means every additional hour an attorney spends on a petition is margin destruction. Yet the work is largely non-delegable: writing the legal brief (the cover letter/petition brief that makes the legal argument) requires an attorney who understands both the law and the specific client evidence. Associates and paralegals can help organize documents, but the synthesis and drafting remains attorney-intensive.

The market is substantial: there are approximately 14,000 immigration attorneys in the US, handling roughly 500,000+ employment-based visa petitions annually, at flat fees averaging $3,000-8,000 per petition. That implies $1.5-4B in annual legal fees just for employment-based visa work, concentrated in a professional segment with acute time pressure and thin margins.

---

## 2. Why This Problem Deserves a Company Now

The immigration visa application workflow is almost perfectly suited to current LLM capabilities:

**Document reading at scale.** An immigration attorney must read and synthesize potentially hundreds of supporting documents. Modern LLMs can read, summarize, and extract relevant evidence from large document sets in seconds. This is one of the clearest, most direct applications of LLM capability to a professional workflow.

**Legal writing with structure and precedent.** Immigration brief writing follows well-established formats (for O-1 petitions: evidence of extraordinary ability across the eight USCIS criteria; for EB-1A: ten criteria, need to meet three; etc.). The legal arguments are not novel; they are template-driven but require tailoring to specific client evidence. LLMs excel at this combination of structured templates with evidence-specific customization.

**High-volume, repetitive structure with high per-unit value.** Unlike general legal drafting (contracts, litigation briefs) which vary enormously, immigration petitions have standardized evidentiary requirements and legal argument structures. This means a system trained on good immigration petition writing can generalize well across new clients with similar profiles.

**Flat-fee model creates perfect incentive alignment.** Because immigration attorneys are paid a fixed amount regardless of time spent, any tool that reduces time-per-petition directly improves their profitability. There is no concern about billing hours being reduced -- the economic benefit is immediate and unambiguous.

---

## 3. What Customers Did Before

Immigration attorneys managing a high-volume practice have historically addressed the time burden of petition preparation through:

1. **Attorney-heavy drafting.** The attorney reads all supporting documents, drafts the petition brief from scratch or from a prior template, and iterates with the client on revisions. This is the dominant model and at 20+ hours per petition, it severely limits how many petitions a single attorney can handle per month.

2. **Paralegal and staff support.** Paralegals organize documents, prepare exhibit lists, and fill in forms. But the actual legal brief drafting -- the core time sink -- remains the attorney domain. Paralegals cannot practice law, so the leverage is limited to administrative organization.

3. **Template libraries and document management systems.** Software like Docketwise, INSZoom, and LawLogix provide case management, forms filling, and client portals, but do not meaningfully help with the brief writing itself. These systems manage the process; they do not do the work.

4. **Outsourcing drafting to contract attorneys.** Some firms use contract attorneys or offshore legal teams to produce first drafts of petitions. This helps with volume but introduces quality consistency issues, communication overhead, and attorney review burden.

The gap in all these solutions is the same: the reading, synthesis, and writing -- which Parley claims represents 80% of the work -- remains attorney-intensive.

---

## 4. Product Mechanics

Parley integrates directly into an immigration attorney workflow and automates three core activities:

**Reading:** The system ingests all supporting evidence (PDFs of academic papers, recommendation letters, pay stubs, employer letters, job postings, media coverage) and extracts the relevant facts, claims, and evidence that support each legal criterion.

**Writing:** Based on the extracted evidence and the applicable legal standard (H-1B specialty occupation, O-1 extraordinary ability criteria, EB-1A criteria, etc.), Parley drafts the petition brief -- the cover letter and legal argument that presents the client case to USCIS. This is the highest-value, most time-intensive part of the attorney work.

**Compiling:** The system organizes the supporting evidence into a properly formatted exhibit packet that corresponds to the citations in the brief.

The product is positioned as delivering 80% of the work required to file a visa application. The attorney role shifts from drafter to reviewer and editor -- still responsible for the legal work product, but spending 80% less time getting there.

The 14-day free trial with no credit card (per the waitlist page) suggests a low-friction trial-to-conversion model aimed at getting attorneys to experience the time savings firsthand before committing.

---

## 5. Key Wedge and Differentiation

Parley starting wedge is precisely defined: work visas and green cards for immigration lawyers. This is a deliberate choice of a narrow, high-pain, high-frequency, flat-fee workflow that is essentially tailor-made for LLM automation.

The key differentiation relative to general legal AI tools (Harvey, Lexis AI, Thomson Reuters CoCounsel): Parley is immigration-specific, meaning the system understands the specific USCIS evidentiary criteria for each visa category, the legal argument structure that resonates with adjudicators, and the formatting requirements for petition packages. A general legal AI tool requires significant attorney prompting and editing to produce immigration-quality output; Parley should produce immigration-ready output with minimal attorney modification.

The workflow integration model -- described as integrating directly into a lawyer workflow rather than being a standalone tool -- is also important. The best legal AI products become embedded in how attorneys work rather than being a separate tool they have to switch to.

---

## 6. Customer Profile

**Primary buyer:** Immigration attorney or immigration law firm partner. Specifically, attorneys who handle employment-based immigration (H-1B, O-1, EB-1, L-1, TN, green cards) for technology companies and their employees. These attorneys are concentrated in major tech hubs (San Francisco Bay Area, New York, Seattle, Austin) and serve both large tech companies and individual professionals.

**Ideal customer characteristics:** A mid-size immigration firm (3-15 attorneys) doing 20-100+ petitions per month where attorney time is the bottleneck on growth. The economic buyer is the managing partner or firm owner who is directly impacted by the margin pressure of time-intensive petitions.

**Trigger event:** A busy quarter, a tech company client that just conducted a round of layoffs triggering a wave of new H-1B filings for new employers, a premium processing deadline crunch, or a partner reviewing the economics of a flat-fee practice and realizing how thin margins are.

**Secondary market:** Corporate in-house immigration counsel at large tech companies that handle some immigration work internally and could use AI to manage the drafting burden on their legal team.

---

## 7. Business Model and Pricing

The pricing model based on the product is likely:

- **Per-petition pricing:** Attorneys pay per visa application drafted, aligning cost with the value delivered per transaction. Given flat fees of $3,000-8,000 per petition, there is significant room for a per-petition tool fee of $100-500 that still dramatically improves attorney economics.
- **Subscription pricing:** Monthly or annual subscription with a volume allowance, suitable for higher-volume firms that want predictable costs.
- **Freemium/trial model:** The 14-day free trial suggests a product-led growth motion where attorneys experience the time savings before committing to a subscription.

The economics are compelling: if Parley saves an attorney 16 hours on a petition (reducing 20 hours to 4 hours of review and editing), and that attorney bills at $400-600/hour, the time value saved is $6,400-9,600 per petition. A tool priced at $200-500 per petition would have an extremely favorable ROI for the attorney, making willingness-to-pay high.

---

## 8. Competitive Landscape

**Case management systems (Docketwise, INSZoom, LawLogix, Clio):** These dominate immigration law firm software adoption but focus on forms, workflow, and client portals -- not brief drafting. They are more likely partners or integration points than direct competitors.

**General legal AI platforms (Harvey, Lexis AI, Thomson Reuters CoCounsel):** These are well-funded and capable of immigration brief drafting with appropriate prompting. The risk is that a large law firm already using Harvey could configure it for immigration work. Parley bet is that immigration-specific training and workflow integration produces materially better output with less attorney effort than a general-purpose tool.

**Immigration-specific AI startups:** This is an emerging category. Consumer-facing tools like Visabot focus on simpler visa categories -- different market than employment-based petitions handled by attorneys. The employment-based attorney-facing market appears less crowded.

**Horizontal expansion risk:** If Harvey or another well-funded generalist legal AI decides immigration is a valuable vertical and builds specific immigration tooling, they would be dangerous competitors given their distribution into large law firm IT departments.

---

## 9. Expansion Path

**Near-term:** Deepen immigration coverage -- add support for more visa categories (L-1, TN, EB-2 NIW, PERM labor certification), improve brief quality to reduce attorney editing time further, and build integration with dominant case management systems (Docketwise, Clio) so that Parley becomes part of the existing workflow.

**Medium-term:** The tagline is automating flat-fee legal work, starting with immigration. Next categories should share the key attributes: standardized document-intensive workflows, fixed-fee pricing, and high frequency relative to attorney time spent. Estate planning (wills, trusts), trademark applications, residential real estate closings, and entity formation all qualify.

**Long-term:** Parley could become the platform for AI-enabled flat-fee legal work across multiple practice areas, potentially expanding to serve legal consumers directly for the simplest category of filings.

**Platform potential:** The attorney workflow integration gives Parley a distribution advantage into law firm relationships that generalist tools lack. If they can become the trusted immigration tool for 1,000 immigration firms, expanding into adjacent practice areas through those relationships is a natural and cost-efficient growth path.

---

## 10. What Is Missing from Public Data

- **Revenue and customer count:** With a 3-person team in S24, the company has had roughly two years to generate traction. How many immigration law firms are paying customers, and what is the current ARR?
- **Output quality benchmark:** The 80% time reduction claim is compelling but needs validation. What is the average attorney edit time on a Parley-drafted brief versus a blank-page draft?
- **Attorney trust and liability:** Immigration attorneys sign their name on petitions submitted to USCIS. How confident are they in Parley output quality, and what does the review process look like?
- **Integration depth:** Which specific practice management systems does Parley currently integrate with, and what is the friction of adopting a new tool for an attorney already using another workflow?
- **Expansion roadmap:** The flat-fee legal work positioning suggests ambition beyond immigration, but the roadmap for which category comes next is not public.
- **Model quality and hallucination risk:** In legal drafting, factual errors can have serious professional consequences (bar complaints, malpractice claims). How does Parley handle the risk of AI-generated content that misstates or fabricates evidence?

---

## 11. Founder Interview Questions

1. What is the average attorney time per petition before and after Parley, based on real customer data -- and how does this compare to the 80% time reduction claim in your pitch?

2. What are your approval rates for USCIS petitions drafted with Parley assistance, and how do these compare to the attorney baseline? Is there any evidence that Parley-assisted petitions have different outcomes than attorney-only petitions?

3. How do you address attorney professional responsibility concerns -- specifically, the risk that an attorney submits a petition brief containing factually incorrect statements generated by AI and faces a bar complaint or malpractice claim?

4. You have three founders with complementary backgrounds (LinkedIn AI/product, startup engineering, PE/energy). How did this specific team come together, and what drew each of you to immigration law as the starting wedge?

5. The competitive threat from Harvey AI and Thomson Reuters CoCounsel is real -- both are well-capitalized and are building immigration-specific capabilities. What is your moat when a large law firm that already uses Harvey decides to configure it for immigration drafting?

6. Walk me through your current customer profile -- what is the size of the average firm, how many petitions per month do they file, and how did you acquire your first 10 paying customers?

7. The flat-fee legal work positioning implies ambition to expand beyond immigration. Which practice area comes next, and what evidence do you have that your immigration-trained system will generalize to that area without significant rebuild?

8. What does attorney adoption friction look like -- do immigration firms typically adopt Parley firm-wide immediately, or is it attorney-by-attorney? What are the most common objections in the sales process?

9. Immigration petition volume is significantly influenced by USCIS policy, H-1B lottery results, and broader immigration policy. How do you think about the business risk if immigration volumes drop materially due to policy changes?

10. You offer a 14-day free trial with no credit card required -- what does your trial-to-paid conversion rate look like, and what are the characteristics of attorneys who try the product but do not convert to paying customers?
