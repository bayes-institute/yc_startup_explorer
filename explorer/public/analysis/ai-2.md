# &AI — VC Analyst Investment Memo

**YC Batch:** S24 | **Location:** San Francisco, CA | **Category:** LegalTech / SaaS / B2B
**Team:** 2 founders (7 employees) | **Founded:** 2024 | **Website:** https://www.tryandai.com/
**Data Confidence:** High — Website and product page crawled with detailed feature descriptions; founder backgrounds are directly relevant and well-documented

---

## Industry Reality and Underlying Pain

Patent litigation is one of the most intellectually demanding and economically consequential areas of legal practice. A single patent case can involve millions of dollars in fees, years of litigation, and outcomes that determine whether a company can commercialize its technology or must pay licensing fees indefinitely. The core work product of patent litigation — claim charts, invalidity contentions, prior art searches, and technical expert analysis — requires simultaneously deep technical understanding (of the underlying technology), deep legal understanding (of patent doctrine and claim construction), and exhaustive research across millions of patent documents and technical publications.

The research burden alone is staggering. A thorough prior art search for a single patent claim requires reviewing thousands of patents (the US patent database contains over 10 million issued patents), technical papers, product documentation, and industry publications, all for documents that might predate the patent's priority date and disclose the claimed invention. Historically, this work was done by paralegals and junior associates who searched manually through patent databases like Google Patents, Espacenet, and the USPTO database, supplementing with technical literature searches through tools like IEEE Xplore and Google Scholar. A comprehensive prior art search for a single contested patent could take dozens of hours.

Claim charting — the process of mapping specific patent claims element-by-element against accused products or prior art — is similarly labor intensive. A claim chart for a complex patent with dozens of claims, each with multiple elements that must be matched against specific features of a product or prior art document, requires careful technical and legal analysis that cannot be templated. Patent litigators at major firms have traditionally relied on technical consultants (often PhDs in the relevant technology area) to do this work, adding cost and coordination overhead.

## Why This Problem Deserves a Company Now

The timing for &AI (founded 2024, YC S24) is driven by two developments: the maturation of LLMs capable of understanding technical documents in a way that is useful for legal analysis, and the construction of comprehensive patent databases accessible via API that can be searched semantically.

For patent litigation specifically, GPT-4 and Claude 2/3-class models represent the first LLMs capable of reading a patent claim, understanding its technical scope, reading a prior art document, and making a substantively useful assessment of whether the prior art discloses the claimed elements. Earlier models produced plausible-sounding but factually wrong analysis that experienced patent litigators could not trust. The current generation is different — the output quality is high enough to be genuinely useful as a starting point that an experienced attorney can review and refine, rather than as a novelty that requires complete redoing.

The founder backgrounds are directly relevant: Caleb Harris did technical consulting in patent litigation for Fish & Richardson and Gibson Dunn (two of the most elite IP litigation firms), giving him firsthand knowledge of what that work looks like at the highest level. This is the rarest type of founder for this problem — someone who has done the actual work being automated.

## What Customers Did Before

Patent litigators before &AI managed this research through a combination of human labor and specialized tools. Large IP litigation firms employed teams of technology specialists and paralegals who performed prior art searches using tools like Derwent Innovation (Thomson Reuters), PatSnap, or Anaqua — enterprise patent analytics platforms costing $50-200K/year that provided better search than Google Patents but still required human review of results. Smaller firms without the budget for these enterprise tools used Google Patents and manual research, which was slower and less comprehensive.

Claim chart preparation was entirely manual — an attorney or technical consultant would read the patent, identify each claim element, find the corresponding feature in the accused product's technical documentation, write a description of how the product meets the element, and format this into a structured document. A simple claim chart for a four-claim patent might take 10-15 hours; a complex claim chart for a patent with 20 claims, each with 8 elements, could take 80-120 hours of billable time.

For business development (pitching new patent litigation cases), attorneys did quick assessments to evaluate whether a case was worth pursuing — an informal prior art search, a rough claim chart, and a gut assessment. The quality and depth of this initial analysis varied enormously based on the time available, often leading to cases being pursued or declined on incomplete information.

## Product Mechanics

&AI is a collaborative workspace platform for patent litigators. Based on the product page, the platform has five core capabilities.

Prior Art Search covers 60M+ patents plus the full internet of NPL (non-patent literature) and products. This is a meaningfully comprehensive database that goes beyond standard patent search tools by including the technical literature and product documentation that frequently contains the best prior art. The search is presumably semantic — finding prior art based on the conceptual disclosure of the claimed invention rather than keyword matching.

Claim Charts generates litigation-ready claim charts in minutes. This is the highest-value automation in the product: converting what was a 20-80 hour task into a minutes-long process represents a dramatic productivity improvement. The quality threshold for "litigation-ready" is high — the output needs to withstand scrutiny from opposing counsel and judicial review.

Business Development supports both plaintiff (identifying products that infringe a patent portfolio) and defense (finding prior art to challenge asserted patents) case development. This is the tool for monetizing a patent portfolio or for quickly assessing whether a new case is worth taking.

Invalidity Analysis builds arguments for invalidity under 35 U.S.C. sections 101, 102, 103, and 112 — the primary legal theories for challenging a patent's validity. This requires understanding both the legal standards under each section and how to apply them to specific patent claims and prior art.

Infringement Detection finds evidence of use faster with product search and analysis — helping litigators find specific product features that correspond to patent claim elements in the accused infringer's products.

The product is described as confidentiality-protected ("protect confidentiality with confidence"), which is essential for legal use — attorneys have ethical obligations around client confidentiality that cloud AI tools must take seriously.

The advisory board includes named senior partners at major IP litigation firms: Charles Calkins (McDermott Will & Emery), Tigran Guledjian (Cooley), and other named practitioners, which suggests deliberate relationship building in the elite IP litigation community.

## Key Wedge and Differentiation

The primary wedge is the depth of technical expertise embedded in the product. Caleb Harris's background doing technical consulting for Fish & Richardson and Gibson Dunn means &AI understands what patent litigators at the highest level actually need — not just automated search and chart generation, but the specific quality standards, formatting conventions, and analytical frameworks that are accepted in patent litigation practice.

The 60M+ patent database combined with full internet NPL coverage is a genuinely differentiated research capability. Most patent tools (even enterprise tools like Derwent) focus on the patent database; the addition of comprehensive technical literature and product documentation search addresses a real gap in prior art coverage that has caused cases to be lost because available prior art was missed.

The advisor network of named senior IP litigators at major firms serves both as a product validation signal and as a distribution channel. Attorneys who trust their colleagues' recommendations and know that recognized practitioners have vetted the product are more likely to adopt it.

## Customer Profile

The primary buyer is the patent litigation partner at a law firm — either a boutique IP litigation firm, an IP practice group at a major firm, or in-house IP counsel at a corporation with an active patent portfolio. The user is the attorney or technical specialist doing the actual work — researching prior art, generating claim charts, preparing invalidity contentions.

The use case varies by firm type. Boutique IP litigation firms often take cases on a contingency basis, meaning they bear the cost of case development upfront and need tools that let them evaluate cases quickly and prepare work product efficiently. Large firm IP groups bill hourly and face pressure from clients to use AI tools that reduce billable time for tasks that feel like commodity research work. In-house counsel managing patent portfolios need portfolio monetization analysis and defense preparation.

## Business Model and Pricing

Pricing is not publicly disclosed. The model is inferred to be annual SaaS contracts with law firm or enterprise customers, priced per seat or per firm access. Given the clear ROI (eliminating tens of hours of billable time per matter), the willingness to pay is high — law firms that bill $400-800/hour for partner and senior associate time would pay substantial annual fees for a tool that meaningfully accelerates their work. The 7-day free trial CTA on the website suggests a self-service onboarding path at some tier.

## Competitive Landscape

The patent litigation AI space has become competitive quickly. Named competitors or adjacent players include: Anaqua, CPA Global, and Dennemeyer (enterprise patent management platforms adding AI features), PatSnap (patent analytics with AI search capabilities), Specifio (AI claim chart generation, direct competitor), ClaimMaster (patent drafting and analysis software), and the general-purpose legal AI platforms like Harvey AI and Casetext/Thomson Reuters CoCounsel that are expanding into patent-specific workflows.

Specifio is the most direct competitor specifically targeting claim chart generation. Harvey AI has substantial funding and is expanding into patent work. The competitive question is whether &AI's patent-litigation-specific depth — the claim chart quality, the invalidity analysis frameworks, the prior art search comprehensiveness — is sufficient to win against better-funded generalist legal AI platforms.

## Expansion Path

The natural expansion from patent litigation tooling is into the broader IP practice lifecycle: from litigation support (the current focus) to patent prosecution support (drafting and filing patents), patent portfolio management (tracking expiration dates, maintenance fees, coverage gaps), and IP strategy consulting tools (helping companies understand their competitive IP position). Each of these is a meaningful adjacent market with similar buyers.

Geographic expansion to key patent markets — Europe (EPO filings), Japan, and China — would significantly expand the addressable market, though the legal frameworks are different and the research databases have different coverage.

## What Is Missing from Public Data

The product page is detailed on feature descriptions but light on specifics: the search database coverage methodology, the claim chart output quality (example outputs), and the accuracy benchmarks are not provided. Revenue metrics and customer count are not available. The advisory board members are named but their specific roles (equity advisors vs. advisory board members) and level of endorsement are not detailed. Pricing is entirely absent from public data. Whether the 7-day free trial leads to a credit card capture or is truly a no-friction trial is not clear.

## Founder Interview Questions

1. What is your current ARR and number of law firm customers, and what is the average contract value for a typical boutique IP firm versus a large firm IP group?
2. Your prior art search covers 60M patents plus NPL — what is the search quality like in practice? Can you show a case where &AI found prior art that human researchers missed?
3. Harvey AI and Thomson Reuters CoCounsel have substantially more resources and are expanding into patent work — what is your specific advantage in head-to-head comparisons with these platforms?
4. Claim chart quality is the hardest bar to clear for litigation-ready work product — what is your rejection or revision rate when you provide claim charts to attorneys, and how has it improved over time?
5. The confidentiality protections are described but not specified — what is the actual technical architecture for ensuring client information is not used to train models or shared with other users?
6. Your advisor network includes senior IP partners at major firms — are any of these firms paying customers, and how are you leveraging those relationships for distribution?
7. What does the typical onboarding look like for a new firm, and what is the time from first login to the first claim chart submitted in a real case?
8. Are you seeing more traction on the plaintiff side (patent assertion / portfolio monetization) or the defense side (invalidity analysis and prior art search)?
9. What is the retention rate at the end of the first contract period — are firms renewing, and if not, what is the primary reason for non-renewal?
10. Caleb's background is in technical consulting at elite IP firms — how has that shaped your pricing strategy, and are you going after the elite firm market first or starting with smaller boutique IP firms?
