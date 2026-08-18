# Gale — Investment Memo

**Batch:** W25 | **Location:** Vancouver, Canada (serving US market) | **Stage:** Early | **Team Size:** 3
**Founders:** Rahul Gudise (CEO, ex-NVIDIA/Tesla, CS Waterloo), Haokun Qin (MLE, ex-Viavi, Math Waterloo), Rishabh Sambare (ex-Tesla energy trading, Math+CS Waterloo)
**Category:** AI, Immigration Tech, Legal Tech, HR Tech, B2B

---

## 1. Industry Reality and Underlying Pain

US business immigration is a $7-10 billion annual industry built almost entirely on professional services. Employers who need to hire or retain foreign nationals must file visa petitions — primarily H-1B, L-1, O-1, and employment-based green cards — through a system that is document-heavy, compliance-critical, opaque, and slow. USCIS receives 780,000+ H-1B registrations per year for 85,000 cap-subject slots. A successful petition requires assembling hundreds of pages of documentation, meeting precise legal standards, and navigating a process where a single error can result in a Request for Evidence (RFE) or denial that can cost an employee months of work authorization uncertainty.

The financial and operational burden on employers is severe. Traditional immigration law firms charge $5,000-$15,000 per H-1B petition in attorney fees, plus USCIS filing fees ($730-$4,730 depending on company size and processing speed). The process from engagement to approval takes 3-6 months in regular processing. Large companies use managed service providers (Envoy Global, Fragomen) at comparable or higher cost. Startups and mid-market companies often cannot afford either and rely on HR generalists with limited immigration expertise — creating significant compliance risk.

The underlying pain is not just cost but unpredictability. Immigration status is binary and consequential: an employee on a work visa cannot work if their status lapses or their petition is denied. HR teams responsible for immigration compliance often have no real-time visibility into petition status, upcoming deadlines, or the likelihood of approval. Missing a cap filing window, a status extension deadline, or an I-9 re-verification requirement can expose the employer to legal liability and the employee to deportation risk.

---

## 2. Why This Problem Deserves a Company Now

**The talent market demands global hiring; immigration infrastructure has not kept pace.** Tech companies — especially startups — increasingly hire internationally. Engineering talent is globally distributed, and the best candidates often require visa sponsorship. The H-1B cap lottery means companies must run a highly coordinated annual process in March, with approvals in October — a 6-month coordination cycle that strains small HR teams.

**AI can now handle document-intensive, rule-driven legal workflows.** USCIS petitions are highly structured. The forms, supporting documentation requirements, and legal standards are defined and stable. LLMs and document automation tools can draft petition support letters, extract relevant information from educational credentials and employment records, and track compliance deadlines in ways that required expensive attorneys just a few years ago.

**Automation has been proven adjacent to this market.** Boundless, Marker, and other companies have demonstrated that immigration form automation works for consumer-facing green card applications. The B2B employer market — larger, more complex, more valuable — has not been systematically attacked with the same technology.

**The team has demonstrated they can build this.** Rahul Gudise previously built "Canada's first instant immigration PDF filler and automation suite" — direct evidence of domain-specific automation competence. The team has personal immigration experience (Haokun Qin immigrated twice in 20 years) that grounds product decisions in real user pain.

---

## 3. What Customers Did Before

Employers managing immigration without Gale have had three options, each with significant drawbacks:

- **Traditional immigration law firms (Fragomen, Berry Appleman and Leiden, Ogletree Deakins):** High quality but expensive ($5,000-$15,000+ per petition), slow communication, and not technology-integrated with HR systems. Most firms charge regardless of outcome.
- **Managed immigration services (Envoy Global):** Software platforms paired with attorney networks. Higher tech integration than law firms alone, but still expensive and not designed for startups. Envoy charges per employee per year plus per-petition fees.
- **DIY with in-house HR:** Companies with small HR teams attempt to manage immigration with templates, outside counsel for complex cases, and manual deadline tracking in spreadsheets. This is high-risk — compliance failures are common and consequential.
- **Consumer tools (Boundless, RapidVisa):** Designed for individual green card applicants, not employer-sponsored petitions. Cannot handle employer-side legal and compliance obligations.

None of these options give employers what Gale proposes: a technology-first, data-driven platform that manages the full petition lifecycle affordably and integrates with existing HR infrastructure.

---

## 4. Product Mechanics

Gale operates as an end-to-end immigration platform for US employers:

**Workflow automation:** Automates document collection from employees and employers, form preparation (I-129 and supporting documentation for H-1B; corresponding forms for L-1, E-2, EB-2, EB-3), and submission coordination. The "instant PDF filler" ancestry suggests strong document automation capability.

**Attorney coordination:** Gale coordinates with independent attorneys rather than building an in-house legal team. This keeps Gale in the software/platform role rather than the legal services role, reducing regulatory risk while maintaining quality. Independent attorneys review and sign petitions; Gale handles data assembly, preparation workflow, and client communication.

**Compliance tracking:** Ongoing status tracking for active visa holders — I-94 expiration, petition status, upcoming renewal deadlines, H-1B cap filing calendar.

**HR system integration:** Integration with HR systems to link immigration status to employee records, enabling HR teams to see visa status and deadlines without a separate system.

**Data-driven approach:** The founders describe Gale as "data-driven" — likely using USCIS approval data, RFE pattern data, and officer decision history to inform petition strategy. If true, this is a meaningful differentiator: knowing which evidence types are most persuasive for a given visa category, which occupational codes trigger scrutiny, and which documentation patterns correlate with approval rates allows Gale to optimize petitions beyond what a generic attorney would do.

---

## 5. Key Wedge and Differentiation

**Data-driven petition optimization.** USCIS publishes outcome data on H-1B petitions including approval rates by employer, occupation, and visa type. Gale's data-driven framing suggests they use this and potentially other datasets to inform which evidence to include, how to structure specialty occupation arguments, and where to allocate attorney review time. If this claim holds up, it is a genuine technical moat.

**Startup-specific product fit.** The company explicitly targets startups. Startups have unique immigration needs (multiple founders and early employees on various visa types, limited HR infrastructure, budget sensitivity) that incumbent services do not serve well. Gale can build a product deeply fitted to this segment before expanding.

**Team credibility in the problem.** Two of three founders have personal immigration experience. The CEO built immigration automation in Canada. This is the right founding team to understand where processes break down and where automation is feasible versus risky.

**Speed positioning.** The YC launch is titled "Fast and Data-Driven Business Immigration" — speed is the primary value proposition. In a market where 3-6 month timelines are standard, meaningful acceleration is a powerful selling point for companies that need a hire working soon.

---

## 6. Customer Profile

**Primary target:** US tech startups and growth-stage companies with international hiring needs. Specifically:
- Startups that have hired or want to hire engineers, designers, or product managers who require H-1B sponsorship.
- Companies in the H-1B cap lottery cycle (registration in March, petitions due April-June, start dates October 1).
- YC-backed companies are a natural first customer base given Gale's own YC status.

**Secondary target:** Mid-market companies (50-500 employees) with a mix of visa types and no dedicated immigration counsel.

**Buyer:** HR Director or People Operations lead for smaller companies; VP HR or Chief People Officer for mid-market. At startups, often the CEO or COO is directly involved in the first immigration sponsor decision.

---

## 7. Business Model and Pricing

Not publicly disclosed. Based on market context:

- **Per-petition fee model:** Charge per petition filed, likely $1,500-$4,000 per petition (versus $5,000-$15,000 at law firms), where the saving is shared between Gale and the client.
- **Annual subscription + per-petition:** Charge a platform fee ($3,000-$10,000 per year) for compliance tracking, deadline management, and HR integration, plus a variable per-petition fee for new filings.
- **Attorney coordination fees:** Gale may take a margin on attorney coordination while passing through some attorney cost.

The economic logic is strong: Gale should be able to deliver H-1B petitions at 30-60% of law firm cost while maintaining attorney oversight. At 30% gross margin on a $3,000 petition (versus $10,000 at a law firm), the unit economics per petition are workable and the customer value proposition is compelling.

---

## 8. Competitive Landscape

**Traditional law firms (dominant market share):**
Fragomen, Berry Appleman, Ogletree Deakins, and hundreds of boutique immigration law firms. Competitive on quality and legal judgment; not competitive on cost, speed, or technology integration.

**Managed immigration services:**
- **Envoy Global:** Largest tech-enabled immigration service. Attorney network, case management platform, HR integrations. Enterprise-focused ($5,000+ per employee per year).
- **Boundless:** Consumer-facing green card automation. Not a direct B2B competitor but demonstrates the automation approach is viable.

**Emerging AI-native competitors:**
- The immigration automation space is attracting attention. Legalpad (acquired by Deel) is the most significant development — Deel has the distribution (global payroll/HR) and is pushing into immigration as a feature of its employer-of-record product.

**The Deel threat is real and worth probing.** Deel Immigration is essentially Gale embedded inside a payroll product. For companies already using Deel for international payroll and EOR, switching to Gale adds friction.

---

## 9. Expansion Path

**Phase 1:** H-1B for US startups. This is the highest-volume, most standardized business immigration case type. Build deep automation and data moats here before expanding.

**Phase 2:** Expand to other nonimmigrant visa types — L-1 (intracompany transfers), O-1 (extraordinary ability), TN (Canada/Mexico), E-3 (Australian nationals). Each adds attorney network and product complexity but the same data-driven optimization logic applies.

**Phase 3:** Employment-based green card process (PERM labor certification, I-140 immigrant petition, adjustment of status or consular processing). This is the most complex, longest-running workflow — 3-10+ years — and historically the most profitable for law firms. Building this capability creates long-term client stickiness.

**Phase 4:** Expand to mid-market and enterprise. Develop deeper HR system integrations (Workday, BambooHR, Rippling), compliance analytics dashboards for HR leaders, and proactive risk monitoring.

**Phase 5:** Use USCIS outcome data and petition performance data to build the best immigration intelligence product in the market — informing not just individual petitions but employer-level immigration strategy, compensation benchmarking for H-1B requirements, and policy impact modeling.

---

## 10. What Is Missing from Public Data

- **Petition count and approval rates:** How many petitions has Gale filed? What is the approval rate vs. the industry average? What is the RFE rate?
- **Attorney network:** How many attorneys are in the network? How are they selected and quality-controlled? What is the liability model if an attorney makes an error?
- **Pricing:** No public pricing. This makes it difficult to model unit economics or assess competitive positioning.
- **HR system integrations:** Which systems are integrated today?
- **Deel Immigration competitive response:** Has Gale encountered Deel in competitive deals?
- **USCIS audit / RFE handling:** How does Gale handle RFEs and audits? Who bears the cost and attorney time for re-filings?
- **Cap-exempt employer focus:** Most tech startups are cap-subject employers (lottery). Has Gale explored cap-exempt employers (universities, nonprofits, research organizations) as a lower-competition segment?

---

## 11. Founder Interview Questions

1. Walk me through the last five H-1B petitions Gale filed — what was the approval/denial outcome, how long did the process take from engagement to approval, and where did human attorney judgment materially change the petition versus what the platform generated?

2. You describe Gale as "data-driven" — specifically, what data are you using to optimize petition strategy, how do you access USCIS outcome data at the level of granularity needed to be useful, and has this data-driven approach demonstrably improved approval rates versus what an attorney filing blind would achieve?

3. Deel acquired Legalpad and is building Deel Immigration as an embedded feature of its global HR platform. If a startup is already on Deel for payroll, why would they use Gale separately?

4. The attorney coordination model keeps Gale out of the legal services role, but it creates a quality control problem — how do you ensure consistency across the attorneys in your network, and who is liable if an attorney error causes a visa denial?

5. H-1B cap registration is in March with a very concentrated demand spike. How does your business handle the seasonality of H-1B work, and what does your revenue look like in the other 10 months of the year?

6. How are you currently acquiring customers — is it through founder networks, YC alumni, inbound from the website, or direct outreach to HR teams — and what is your current CAC and payback period?

7. You are a Canadian-based company targeting US employers. Have you encountered any sales friction from being headquartered outside the US, and what is your US presence plan?

8. Employment-based green cards (PERM/I-140) are a multi-year process that creates very long client relationships. Are you building that capability now, and if not, are you losing clients who start with H-1B and then need green card sponsorship?

9. What happens when USCIS policy changes significantly — for example, if the administration substantially modifies H-1B specialty occupation standards or wage requirements? How does your platform adapt to policy-driven changes quickly?

10. The best outcome for Gale would be a world where every startup uses you for every immigration case indefinitely. What does the product need to do in three years to make that true — and what would cause a startup to leave Gale for a law firm or Envoy?
