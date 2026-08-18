# 10 By 10 (10by10.io) — VC Analyst Investment Memo

**YC Batch:** S17  
**Headquarters:** San Francisco, CA  
**Category:** Recruiting Marketplace / AI-Assisted Talent Matching  
**Team:** 5 employees  
**Website:** https://10by10.io  
**Data Confidence:** Medium — website crawled, but FAQ page content was largely unpopulated

---

## The Industry Reality and Underlying Pain

Technical recruiting in the United States is structurally broken in a specific and surprisingly fixable way. When a company needs to hire a senior software engineer, a VP of Engineering, or a Staff-level backend developer, the standard playbook is to post on LinkedIn, activate two or three recruiting agencies, and wait. The LinkedIn post reaches active job-seekers. The agencies each tap their proprietary candidate databases and networks. Three weeks later, the company has seen 30 candidates — a combination of active applicants and agency-sourced candidates — and moves forward with the best of them.

The problem is that each of those agencies is operating as a silo. Agency A has its own database of passive candidates built over five years of relationship work in the Bay Area. Agency B has a different database, with different coverage, emphasizing different subsets of the engineering talent market. Agency C has a third, partially overlapping, partially distinct pool. The company that hired all three agencies is seeing three narrow slices of the available candidate pool — not the union of them. If the perfect candidate is in Agency B's database but not Agency A's, and the company only called Agency A for this role, that candidate is invisible.

This information asymmetry is the core market failure that 10by10 is designed to fix. The supply of talented candidates exists. The demand from companies exists. The problem is that candidate supply is fragmented across hundreds of independent agency databases that were never designed to cooperate.

The founder, April Chang, experienced this directly. As VP of Engineering at Eventbrite and StyleSeat, and Senior Engineering Director at PayPal and Yahoo, she sat on the hiring side of hundreds of engineering interviews. Her bio makes the frustration explicit: "As VP of Tech Startups, Working With Recruitment Agencies Was Frustrating. As Engineers, We Wanted To Create A Solution." This is the clearest possible founding story — the problem was lived, not imagined.

---

## Market Context and Industry Structure

The US technical recruiting market is large and structurally entrenched. Agency placement fees for software engineers typically run 15-25% of first-year compensation. For a Staff Engineer making $250,000/year, that is a $37,500-$62,500 placement fee. For a VP of Engineering at $400,000 total comp, the fee is $60,000-$100,000. These are large transactions on a per-placement basis.

The market is also highly fragmented on the supply side. There are thousands of independent recruiting agencies in the United States, ranging from one-person boutiques specializing in a single industry niche to mid-size firms with 50 recruiters covering specific geographies or functional areas. No single agency has comprehensive coverage of the senior engineering talent market. The best engineers are passive candidates — they are not on job boards, they are not responding to LinkedIn InMails, but they are in relationships with specific recruiters who have earned their trust over years.

The core failure mode for companies is not that agencies are incompetent — it is that no single agency has comprehensive coverage of the market. The solution is not to find a better agency; it is to aggregate across all of them simultaneously.

10by10 identified that the structural fix is a network-of-networks: a platform where companies connect once and instantly access the combined candidate pool of 100+ agencies simultaneously, while agencies participate because placement opportunities are their incentive — they submit their candidates for free because every submission is a chance to earn a placement fee.

---

## What Companies Did Before 10by10

Before 10by10, companies had three main options for senior technical hiring, all with significant limitations:

**Direct LinkedIn Recruiter:** Expensive ($10,000-25,000/year per seat), limited to active job seekers or those who respond to cold InMail outreach (low response rates for senior engineers), requires internal recruiter time to source and screen. Does not surface passive candidates who are in agency relationships.

**Individual agency relationships:** The standard market approach. Hire 2-3 agencies, run them in parallel, receive their proprietary candidates separately. The problem is you see at most 3 agencies' worth of candidates. Coordinating between agencies adds overhead. No single source of truth for your hiring pipeline.

**Internal talent acquisition team:** Large companies hire internal recruiters who maintain their own candidate networks and source independently. This requires significant headcount investment ($80,000-150,000/year per senior recruiter), takes 6-18 months to build productive networks, and still does not aggregate across external agency databases.

None of these options solve the fundamental problem: there is no mechanism by which a company can access the combined candidate supply of the entire agency market without signing individual contracts with every relevant agency and then manually de-duplicating candidates across all of them.

---

## Product Mechanics

10by10 operates as a marketplace with two sides: employers who need to hire senior technical talent, and recruiting agencies who have candidate relationships.

**Employer side:** A company connects their open engineering roles to 10by10, describes what they are looking for, and specifies their hiring process. 10by10 distributes these job specifications across its network of 100+ agencies. The agencies submit their relevant candidates to 10by10's platform. 10by10's AI layer scores and ranks candidates by relevance, surfaces the most promising ones to the employer, and produces curated introductions tailored to the employer's process.

The website describes this as: "AI + Human Touch." The AI handles the initial matching and ranking; human judgment (either 10by10's team or the employer's team) remains in the loop for final selection. The employer can connect their open roles, receive ranked candidate introductions, and manage the process from a single dashboard.

**Agency side:** Agencies participate by submitting candidates from their databases for relevant open roles. They do not pay to participate. Their incentive is the placement fee: if their candidate is hired, they earn the standard agency commission. By joining 10by10, agencies effectively distribute their candidate relationships across all 10by10 employer relationships simultaneously, increasing their placement opportunities without increasing their business development overhead.

**Key claimed metrics from website:**
- "70%" — context unclear, but likely refers to placement success rate or candidate-to-interview conversion
- "100+" agencies in the network
- "$$$$" — indicating premium fee structure, not a commodity service

**Known customers:** Flexport, Front, Grammarly, Iterable, Monte Carlo, Niantic, Otter.ai, Plaid — a strong reference list of well-funded, engineering-heavy tech companies.

---

## Key Wedge: One Integration Gives You 100+ Agency Networks

The core product insight is elegant in its simplicity: instead of a company signing agreements with 10 agencies and receiving 10 fragmented pipelines, they sign one agreement with 10by10 and receive the combined, AI-ranked output of 100+ agencies.

The information asymmetry is resolved at scale. The company that uses 10by10 is not just seeing more candidates — it is seeing the candidates that are *right* for the role but happen to be in an agency relationship with an agency the company would never have thought to call. That is a qualitatively different hiring outcome.

The aggregation model also has a structural cost advantage for employers: instead of managing and paying 10 separate agency relationships, coordinating introductions, de-duplicating candidates who appear in multiple agency pipelines, and tracking placement fees across multiple invoices, the employer has a single vendor relationship. This administrative simplification alone has meaningful value for busy hiring managers.

The "AI + Human Touch" positioning is also strategically important: for senior engineering roles, pure algorithm-based matching fails because fit is highly contextual and often subjective. Keeping human judgment in the loop for the final introduction step is the right product decision for this market segment. It differentiates 10by10 from fully automated sourcing tools that produce large volumes of low-quality candidates.

---

## Customer Profile

**Who buys:** VP of Engineering, Head of Talent Acquisition, or CEO at a Series A-C tech startup. The pain is most acute at companies with 20-200 employees where engineering hiring velocity is existentially important — every senior engineering hire matters enormously, and the recruiting infrastructure is not yet at the scale of a large tech company.

**Who uses the product:** Hiring managers and internal recruiters who receive candidate introductions through the 10by10 platform and manage the interview pipeline from there.

**The reference customer:** April Chang's own network — VPs of Engineering at Series A-C Bay Area startups who have the same frustration she had. The customer list (Grammarly, Plaid, Niantic, Flexport) reflects exactly this: well-funded but not-yet-massive tech companies where senior engineering hiring is a priority.

---

## Business Model and Pricing

**Inferred model:** 10by10 appears to operate on a success-fee or retainer-plus-success-fee basis rather than pure SaaS. The "$$$$" indicator on the website suggests premium pricing.

The most likely structure:
- **Placement fee (success-based):** 10by10 charges the employer a fee when a candidate sourced through the platform is hired — likely 15-25% of first-year compensation, consistent with standard agency economics. 10by10 then pays the sourcing agency a portion of that fee.
- **Retainer option:** For companies with ongoing high-volume hiring needs, a monthly retainer that includes a guaranteed number of introductions per month.
- **Subscription tier (possible):** SaaS access to the platform with candidate matching tools, separate from placement fees.

Pricing details are not publicly disclosed. Given the 5-person team size and the caliber of the customer list, the company is likely generating meaningful revenue but not at scale.

---

## Competitive Landscape

| Competitor | What They Do | Gap vs. 10by10 |
|---|---|---|
| LinkedIn Recruiter | Direct sourcing tool | Active candidates only; no agency network aggregation |
| Gem | CRM and sourcing analytics for in-house recruiters | Requires your own sourcing; no agency pooling |
| Greenhouse / Lever | Applicant tracking systems | Pipeline management only; not sourcing |
| TopTal / Turing | Vetted freelance marketplace | Contract work; not full-time placement |
| Hired / Triplebyte | Candidate-facing job platforms | Active seekers; no agency network |
| Crosswork / Findem | AI sourcing for in-house teams | Still limited to what internal teams can find |

The key insight is that 10by10 is not competing with LinkedIn or ATSs in the traditional sense — it is aggregating the supply layer that all of these tools are missing. No competitor has built the agency-network-of-networks model at scale.

---

## What Is Structurally Hard About This Business

**Candidate deduplication:** The same candidate likely exists in multiple agency databases. When 10by10 aggregates across 100 agencies, it needs to identify duplicate candidates (same person submitted by Agency A and Agency B) and either surface them once or determine attribution. This is technically and contractually complex.

**Agency incentive alignment:** Agencies participate because they can earn placement fees. But agencies also have competitive dynamics with each other. An agency that consistently loses placements to other agencies on the platform may become less active or withhold their best candidates. Maintaining strong agency engagement requires ongoing relationship management.

**Placement attribution:** If a candidate is in 10by10's system because Agency A submitted them, but the employer finds and contacts them through another channel, who owns the placement? These edge cases create legal and relationship disputes that require careful contractual design.

**Hiring freezes:** The tech hiring market contracted sharply in 2022-2023. A marketplace for senior engineering talent is directly exposed to macroeconomic cycles in ways that SaaS tools are not.

**Geographic concentration:** This model works best in markets with dense agency networks — San Francisco, New York, Seattle. It becomes less effective in less agency-dense markets, which limits geographic expansion.

---

## Expansion Path

The near-term expansion is functional: 10by10 started with senior engineering talent but could expand to adjacent technical functions (data science, ML, product management, design). Each expansion adds a new segment of agency relationships to the network.

Geographic expansion requires building agency networks in new markets — a significant relationship-building investment. New York is the natural second market; Austin, Seattle, and Chicago are logical thirds.

The platform's longer-term opportunity is to become the standard operating layer for technical recruiting — the place where employer hiring decisions and agency candidate relationships meet. If 10by10 reaches scale, it becomes the default candidate routing layer between companies and agencies, generating data on what types of candidates succeed in what types of roles that no individual agency or employer has access to.

---

## What Is Missing from Public Data

- Specific pricing details and placement fee structure not publicly disclosed
- Actual placement metrics (how many placements, average time-to-hire, quality of hire vs. direct agency sourcing) not published
- Revenue or ARR not disclosed
- Agency network composition — which agencies are in the network, their specializations and geographic coverage — not described
- How candidate deduplication is handled contractually with agencies
- What happened to the business during the 2022-2023 tech hiring slowdown
- The FAQ pages were largely empty in our crawl — no Q&A content available

---

## Founder Interview Questions

1. What happened to the business during the 2022-2023 tech hiring freeze? Did placement volumes drop significantly, and if so, how did you maintain the agency network and company through that period?

2. How do you handle candidate deduplication — if the same candidate is in Agency A and Agency B's databases and both submit them, who gets the placement credit and fee when they are hired?

3. What does the agency engagement look like on an ongoing basis? Do the same agencies consistently submit high-quality candidates, and what percentage of agencies in the network are actively submitting vs. dormant?

4. The customer list is impressive — Grammarly, Plaid, Niantic. How long does it typically take to land a company of that caliber as a customer, and what does the sales cycle look like?

5. You have been operating since 2017. The business is still at 5 people. Is the deliberate decision to stay small driven by the economics of the placement fee model, or is there a strategic reason for staying lean?

6. What is the average time-to-first-introduction and time-to-hire for a role that goes through 10by10, compared to a company using agencies directly?

7. Are you charging employers a success fee per placement, a monthly subscription, or some hybrid? And what is the typical fee for a Staff Engineer or VP of Engineering placement?

8. How does your platform handle roles that receive no candidates from the agency network — are there roles or geographies where the network has poor coverage?

9. What would it take to expand this model beyond Bay Area/NY tech companies into other US cities or into international markets like London or Berlin where agency networks exist?

10. What is your long-term vision — is 10by10 a specialized tool for senior engineering recruiting, or does this become a general recruiting OS for any function where agency networks dominate?
