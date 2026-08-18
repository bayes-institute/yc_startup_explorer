# Investment Memo: Usul

**Batch:** S24 | **Stage:** Seed | **Team:** 15 | **Location:** San Francisco, CA
**Founders:** Jarren Reid (Stanford CS, ex-Palantir, MITRE), Oliver Gomez (Stanford CS AI + Econ, ex-Palantir), Joonghyun Lee (UMich ECE, Stanford Aero/Astro)
**Notable:** $3.3M raised; $12B in contracts won through platform; NYT, Inc., Tectonic Defense coverage; Usul x Palantir partnership

---

## 1. Industry Reality and Underlying Pain

The US federal government and allied nations spend approximately $8 trillion annually on government contracts across defense, IT, healthcare, energy, and infrastructure. Despite this scale, the market for winning those contracts remains astonishingly inefficient. Opportunity identification is fragmented: SAM.gov (the US government's central contracting database) lists tens of thousands of active solicitations, but discovery, filtering, and tracking across 60+ allied nations requires monitoring dozens of portals in multiple languages with inconsistent formatting standards.

Beyond discovery, the actual process of pursuing a government contract is enormously labor-intensive. Each bid requires understanding the agency's acquisition history, the incumbent contractor's weaknesses, who the program managers and contracting officers are and what they care about, which partners and subcontractors to team with, and how to write a compliant and compelling proposal. This workflow traditionally required large BD (business development) teams, expensive Beltway consultants, and deep institutional relationships -- resources that only large prime contractors (Lockheed, Raytheon, Booz Allen) could maintain at scale.

The result is a Valley of Death for companies trying to win initial government contracts: technically capable companies fail not because their products are inadequate but because they cannot navigate the procurement process.

---

## 2. Why This Problem Deserves a Company Now

Three forces create the market timing: (1) The US government has explicitly prioritized non-traditional contractor access through vehicles like OTAs (Other Transaction Authorities), SBIR/STTR programs, and the Defense Innovation Unit -- creating formal pathways that an AI platform can systematically identify and match to company capabilities. (2) LLMs are now capable of reading and summarizing government solicitations, extracting evaluation criteria and requirements, and generating structured bid frameworks -- tasks that previously required experienced GovCon professionals. (3) The defense tech startup ecosystem has grown dramatically post-2022 (Anduril, Shield AI, Palantir's expanded government work, etc.), creating a large new cohort of companies that need government market access but lack traditional BD infrastructure.

The Palantir connection is significant: Usul has a disclosed partnership with Palantir, and the founders are ex-Palantir. Palantir has spent 20 years learning how to win government contracts. Its willingness to associate its brand with Usul suggests competitive legitimacy.

---

## 3. What Customers Did Before

Companies trying to win government contracts before Usul used three approaches. First, hire a dedicated GovCon BD team -- expensive (senior people command $200K-$400K+ in the Beltway), slow to build, and dependent on specific personal relationships with contracting officers. Second, engage GovCon consultants and lobbyists -- effective for large contracts but costs often exceed $500K per major pursuit, making it economically irrational for contracts under $10M. Third, buy contract intelligence databases like GovWin (Deltek), Bloomberg Government, or USASpending.gov analytics tools -- these provide data but not strategy, not stakeholder mapping, not teaming recommendations, and not proposal writing support.

---

## 4. Product Mechanics

Usul operates as an AI platform across four functional areas:

Opportunity identification: AI monitors $8 trillion in annual government spending across 60+ nations, parses solicitations in real time, and automatically matches company capabilities to relevant opportunities. This is the discovery layer that replaces manual SAM.gov monitoring and international portal coverage.

Stakeholder and budget mapping: the platform maps funding flows and identifies contracting officers, program managers, and other stakeholders with budget authority for specific programs. This is the intelligence layer -- knowing who to call and why before a solicitation is even issued.

Program shaping: the platform supports pre-solicitation influence -- understanding how requirements are being defined and positioning company capabilities to shape those requirements before the formal bid process begins. This is where contracts are actually won or lost.

Proposal and bid support: auto-applications and bid writing support, helping companies generate compliant proposals faster. This reduces the cost of pursuing each opportunity and enables companies to pursue more opportunities simultaneously.

The $12B in contracts won through Usul (per website) is a meaningful headline metric if accurate -- it validates that the platform creates real economic outcomes, not just activity metrics.

---

## 5. Key Wedge and Differentiation

The wedge is the capability-to-opportunity matching engine combined with the stakeholder intelligence layer. Parsing SAM.gov is table stakes -- multiple competitors do this. What is harder is accurately assessing whether a specific company's capabilities actually match a solicitation's requirements, and mapping the human relationships and budget flows that determine whether a company can win.

The founder profiles are genuinely strong. Jarren Reid (Stanford CS, Palantir, MITRE) and Oliver Gomez (Stanford CS AI + Econ, Palantir) have firsthand experience with how the government buys technology -- from both the contractor side (Palantir winning government contracts) and the government side (MITRE is a federally funded research and development center that works inside DOD acquisition). Joonghyun Lee's aerospace and defense engineering background is relevant to understanding defense acquisition technical requirements.

Media attention (NYT, Inc., Tectonic Defense) and the Palantir partnership at S24 stage is unusually strong signal for a startup this early.

---

## 6. Customer Profile

Three clear customer segments:

Primary: Defense tech startups (companies like Anduril, Shield AI, Joby Aviation, Hermeus -- and hundreds of less well-known companies) that have a compelling technology, have raised venture capital, and need to navigate the government procurement process to land initial DoD contracts. These companies have budget, have urgency, and lack BD infrastructure.

Secondary: Mid-tier defense contractors (companies with $10M-$500M in existing government revenue) who want to expand into new program areas, compete in allied nations, and identify recompete risks for their existing contracts.

Tertiary: Large Fortune 500 companies (non-defense) entering the government market -- IT companies, healthcare companies, energy companies -- who have the product but not the GovCon playbook.

---

## 7. Business Model and Pricing

Usul raised $3.3M, suggesting meaningful early traction justifying seed-level investment. Public pricing is not disclosed. Logical models:

- **SaaS subscription:** Monthly or annual fee for platform access, tiered by company size, number of users, or number of opportunities actively pursued.
- **Success fees:** A percentage of contract value for contracts won through the platform. Aligns incentives strongly but creates lumpy, delayed, difficult-to-attribute revenue.
- **Hybrid:** Base subscription for opportunity monitoring and stakeholder intelligence, plus advisory fees for specific contract pursuits.

For context, GovWin by Deltek charges $15,000-$80,000+ per year for enterprise access. Bloomberg Government charges similar rates. Usul likely prices at or above these ranges given the additional AI-driven workflow features.

The services component (AI Partner for government go-to-market. Experts who win contracts with you) suggests Usul may offer advisory services alongside the software platform -- a common model in GovCon where relationships and judgment matter as much as data.

---

## 8. Competitive Landscape

- **GovWin by Deltek:** The incumbent contract intelligence platform. Comprehensive solicitation database, capture management tools, incumbent tracking. Not AI-native; not focused on stakeholder mapping or program shaping.
- **Bloomberg Government:** Contract intelligence and legislative tracking for sophisticated GovCon players. Data-rich but workflow-poor.
- **Govly / Govbid / Bidspeed:** Emerging AI-powered contract discovery tools. Earlier stage than Usul; more focused on smaller businesses and SAM.gov monitoring.
- **Palantir AIP for Government / Gotham:** Simultaneously a partner and a potential competitor. The disclosed partnership suggests a cooperative rather than competitive relationship.
- **Large GovCon consultancies (Booz Allen, SAIC, Leidos):** These firms have capture teams that do what Usul's platform does, but for their own benefit. They represent the incumbent mode of doing BD that Usul is displacing.

The primary risk is that GovWin/Deltek or Bloomberg Government adds AI-powered opportunity matching and stakeholder mapping as a feature. Usul's advantage is being AI-native and focused on the non-traditional contractor segment.

---

## 9. Expansion Path

Near-term: deepen coverage of the US DoD procurement ecosystem -- more granular program data, better incumbent tracking, stronger proposal generation tools. Establish Usul as the default platform for defense tech startups entering the government market.

Medium-term: expand across allied nations aggressively. The platform already covers 60+ nations, but depth varies. NATO procurement, UK MOD, Australian Defence, Israel defense procurement, and Gulf state defense spending are large markets with US company interest.

Long-term: the stakeholder mapping and budget flow intelligence -- knowing which congressional appropriators fund which programs, which agencies are likely to increase or decrease spending in a given domain -- is valuable not just for BD but for corporate strategy, M&A targeting, and investor intelligence. Expanding the buyer persona to corporate strategy and investment analysts would dramatically increase TAM.

---

## 10. What Is Missing from Public Data

- Revenue figures and customer count. The $12B in contracts won metric is impressive if accurate, but revenue from the platform itself is undisclosed.
- What the Palantir partnership actually entails -- is Palantir a customer, a referral partner, or integrating Usul into their stack for their customers?
- Whether the stakeholder mapping is based on public data (lobbying disclosures, FOIA releases, contracting officer directories) or proprietary sources. Sourcing methodology matters for defensibility and legal risk.
- Win rate data: what percentage of contracts pursued through Usul are actually won by customers? This is the ultimate proof of platform efficacy.
- How proposal auto-generation handles the technical specificity of complex defense solicitations -- generic AI writing tools struggle with classification levels, military-specific terminology, and compliance matrices.
- Team composition beyond founders. A 15-person team should include GovCon domain experts (former contracting officers, capture managers) alongside engineers.
- Whether the services component is a meaningful revenue stream or primarily a sales tool to land SaaS subscriptions.

---

## 11. Founder Interview Questions

1. The $12B in contracts won through Usul is a striking headline claim. How do you calculate that number -- is it total contract value of all awards made to customers who use Usul, and what is the attribution methodology? How much of that would have been won without the platform?

2. The Palantir partnership is disclosed but not detailed. What does it actually entail? Is Palantir a customer, do they refer customers to Usul, or are they integrating Usul's capability into their platform for their government clients?

3. The stakeholder mapping function -- mapping contracting officers, program managers, and appropriators -- relies on some combination of public data and proprietary sources. What data sources power this, and have you received any legal guidance on the boundaries of this intelligence gathering?

4. Jarren, you spent time at MITRE, which is a federally funded research and development center that works inside DoD acquisition. How does that insider view of how the government buys technology inform what you built, and what do most GovCon startups misunderstand about the acquisition process?

5. Program shaping -- influencing how requirements are defined before a solicitation is issued -- is where contracts are actually won. How does the platform support this, and what is the earliest stage in the acquisition lifecycle where Usul's intelligence is actionable?

6. You are pursuing 60+ nations. Which non-US markets are generating the most customer demand today, and what is the operational challenge of maintaining accurate mandate and solicitation data for each of those markets?

7. The auto applications feature suggests the platform can generate proposal responses automatically. How does the proposal generation handle the technical specificity of complex defense RFPs -- particularly classified requirements, security specifications, and compliance matrices?

8. The GovCon BD world is relationship-driven. A former contracting officer with 20 years of relationships is hard to replace with a platform. Are you replacing that person's function, or giving them tools? How do you position Usul to a company that already has a strong BD team?

9. What is your win rate -- of opportunities that customers actively pursue through Usul, what percentage actually win contracts? How does this compare to the industry baseline win rate without your platform?

10. Defense tech as an investment theme has attracted enormous capital since 2022. As more startups enter the government market with Usul's help, does that increase your platform value (more customers) or decrease it (more competition for each contract)? How does your business model respond to a world where the government market becomes more competitive?
