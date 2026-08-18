# Bemlo — VC Analyst Investment Memo

**YC Batch:** W22 | **Location:** Stockholm, Sweden | **Category:** Healthcare Workforce Management / SaaS / AI Scheduling
**Team:** 13 (Alexander Björkenstam, Edvin Fernqvist, co-founders) | **Founded:** 2021 | **Website:** https://www.bemlo.com
**Data Confidence:** Medium — website provides clear product description and positioning; TechCrunch coverage (2022) validates the market category; no revenue, customer count, or ARR is publicly disclosed. The Scandinavian healthcare context is relevant to the product design.

---

## Industry Reality and Underlying Pain

Healthcare staffing is one of the most operationally complex and consequential scheduling problems in any industry. A hospital, nursing home, or home care agency must ensure that each shift has the right number of staff with the right competencies, while respecting labor law constraints (maximum working hours, mandatory rest periods, overtime rules), individual employee contracts (full-time, part-time, on-call arrangements), patient-to-staff ratios mandated by regulatory standards, and employee preferences for shift patterns. Unlike retail or hospitality scheduling, healthcare scheduling failures have direct patient safety consequences: understaffed shifts lead to adverse events, medication errors, and increased nurse burnout.

The Scandinavian healthcare context — Sweden, Norway, Denmark — has several structural characteristics that make the scheduling problem particularly acute. First, public healthcare systems dominate, with hospitals and care facilities operated by municipal or regional authorities subject to public sector labor agreements (collective bargaining agreements that specify scheduling rules with significant specificity). Second, healthcare worker shortages are systemic: Sweden has faced a persistent nursing shortage, and competition for trained nurses between public and private providers is intense. Third, agency staffing — using temporary nurses and care workers from staffing agencies — has become a significant and expensive cost driver, with agency rates often 50–100% above permanent staff costs. Organizations that can reduce agency dependency by scheduling their permanent staff more effectively see immediate and measurable cost savings.

The specific problem Bemlo addresses is the manual scheduling process that remains dominant in healthcare: staffing managers using spreadsheets, WhatsApp groups, phone calls, and email to coordinate shift coverage. This process is slow (scheduling a four-week period can take a manager several full days), error-prone (rule violations are common and only caught after the schedule is published), and creates organizational chaos when schedules change (covering sick calls requires personal outreach to individual nurses). The manager's time spent on scheduling administration is time not spent on clinical supervision, staff development, or patient care — an opportunity cost that healthcare organizations rarely measure but consistently feel.

## Why This Problem Deserves a Company Now

The timing for AI-native healthcare scheduling reflects a specific combination of workforce crisis and technology readiness. The COVID-19 pandemic (which Edvin Fernqvist directly references in his founder bio — he began sourcing PPE and encountered healthcare staffing problems firsthand) dramatically worsened healthcare worker shortages globally as experienced nurses left the profession due to burnout, and the remaining workforce demanded better working conditions as a retention mechanism. Flexible scheduling that honors employee preferences — the central value proposition of AI-native scheduling tools — became a recruiting and retention competitive advantage for healthcare operators.

On the technology side, constraint optimization algorithms for scheduling (which must balance hundreds of hard and soft constraints simultaneously) have matured to the point where AI can generate schedules that are demonstrably better than manual processes in minutes rather than days. The W22 batch timing suggests Bemlo was building during the period when these capabilities became sufficiently reliable to deploy in production healthcare environments.

The founding motivation is unusually credible: Edvin's direct encounter with ICU nurses during COVID, combined with his observation that staffing problems were more operationally pressing than PPE supply, suggests the company was built from genuine domain understanding rather than market opportunity analysis. Gustaf Alstromer (former Airbnb Head of Growth, now YC partner) as group partner indicates YC saw growth potential in the category.

## What Customers Did Before

Healthcare organizations in Scandinavia and across Europe managed scheduling through a combination of tools and manual processes. The most common approach was a scheduling spreadsheet (Excel or Google Sheets) maintained by a head nurse or staffing coordinator, supplemented by a WhatsApp group for last-minute shift swaps and phone calls for sick day coverage. Some larger hospital systems deployed legacy workforce management software (Kronos, now UKG, or regional public-sector workforce tools) that handled time tracking and payroll integration but offered minimal intelligence for schedule generation — they managed the output of human scheduling decisions rather than replacing the human scheduling process.

The specific pain of agency dependency was acute: when permanent staff could not cover shifts, managers would escalate to agency staffing as the last resort, at premium rates. The inability to efficiently identify which permanent staff had availability and willingness to pick up extra shifts — and to manage that process without hours of individual outreach — drove unnecessary agency spend. Bemlo's shift bank functionality (where unfilled shifts can be published to pool staff and agency staff in a unified interface) directly addresses this escalation process.

## Product Mechanics

Bemlo is an end-to-end staffing platform for healthcare organizations, with three core components: AI-automated schedule generation, a shift bank for managing pool and agency staff, and workforce analytics. The scheduling AI takes as inputs the care demands (patient census, required staffing ratios per unit), employee preferences (preferred shifts, days off requests, contract hours), and labor rules (maximum hours per week, mandatory rest periods, required certifications per shift type), and generates an optimal schedule that satisfies hard constraints while maximizing soft preference fulfillment. Remaining unfilled shifts after AI scheduling are published to a shift bank where pool staff (part-time or flexible workers) can self-select, and permanent staff can volunteer for extra shifts at defined rates — reducing the number of shifts that need to escalate to expensive agency staffing.

Agency escalation, when required, is handled within the same platform: managers can send unfilled shifts to procured agencies directly from the Bemlo interface, and agency staff schedules appear in the same calendar view as permanent staff schedules. This eliminates the system-switching friction of managing agency staff in a separate tool while managing permanent staff in another. The mobile app allows employees to view their schedules, request swaps, and pick up open shifts from their phones — replacing the WhatsApp-based informal coordination that is prevalent in most healthcare facilities.

The website references compliance and accuracy as a key value proposition — the AI scheduling engine enforces labor rule compliance automatically, generating schedules that are audit-ready for labor law inspectors and union representatives.

## Key Wedge and Differentiation

Bemlo's key differentiator in the Scandinavian market is the combination of AI schedule generation (optimization-based, not rules-based), shift bank self-service, and agency management in a single platform. Most competing tools address one piece of this workflow: dedicated scheduling tools generate schedules but manage agency in a separate system; agency management platforms handle agency bookings but don't integrate with permanent staff scheduling; time-and-attendance systems track hours but don't generate schedules.

The Sweden-specific labor law compliance capability is also a meaningful moat. Swedish and Scandinavian collective bargaining agreements for healthcare workers contain highly specific rules that vary by union (Kommunal represents care workers; Vårdförbundet represents nurses) and by municipality. Software that correctly models these rules out of the box is a significant implementation cost reduction compared to general-purpose scheduling tools that require extensive configuration.

The preference-based scheduling approach — where the AI optimizes for employee preferences within hard constraints — is a retention differentiator that the website explicitly highlights. Healthcare organizations competing for nurses on retention can offer Bemlo as an evidence of employee-centric management: your preferences are automatically considered, your schedule is available digitally, and you can pick up or trade shifts without calling your manager.

## Customer Profile

Bemlo's primary customer is a healthcare organization in Scandinavia operating with significant shift-based staffing: hospitals (particularly nursing units, ICUs, and emergency departments), nursing homes and elder care facilities, home care agencies, and psychiatric care organizations. Company size ranges from small facilities (10–50 care staff) to larger regional hospitals with hundreds of nurses across multiple units.

The buyer is typically the operational director or staffing director, sometimes the head nurse of a unit who champions the tool for their floor. In Swedish public healthcare, procurement often involves a formal tender process with IT and procurement involvement. Private care operators have shorter decision cycles. The user base is both managers (who generate and manage schedules) and frontline staff (who view schedules and pick up shifts via the mobile app).

## Business Model and Pricing

Bemlo is a B2B SaaS company with subscription pricing per organization, likely based on the number of employees managed on the platform or the number of facilities. (Inference — no pricing is publicly disclosed.) Healthcare SaaS tools in this category typically price in the range of €5–€25 per employee per month, with enterprise pricing for large hospital systems. For a nursing home with 100 care staff, this implies €500–€2,500/month, or €6,000–€30,000/year.

The cost justification is strong: if Bemlo's shift bank and preference-based scheduling reduces agency staffing dependency by even 10%, the savings for a 100-person care facility spending €500,000/year on agency staffing would be €50,000 — a clear positive ROI on software costs. This makes the sales conversation straightforward for financially oriented buyers.

## Competitive Landscape

The healthcare workforce management software market is crowded globally but less competitive in the specific Scandinavian context. Global incumbents include Kronos/UKG (large enterprise, expensive, US-centric), Shiftboard and Deputy (general-purpose shift scheduling without healthcare-specific compliance), and Lanteria (Microsoft ecosystem-based). Healthcare-specific European competitors include Quinyx (Swedish, founded 2005 — the most direct incumbent) and Workday's workforce management module. Quinyx is the most relevant competitor: also Swedish, also serving healthcare alongside retail and hospitality, with an established customer base and significant funding.

Bemlo's differentiation from Quinyx is the AI scheduling generation capability (Quinyx is a scheduling tool rather than a schedule generator) and the unified agency management within the same platform. International healthcare workforce startups targeting similar problems include Petal (Canada), Allocate (UK), and Proshift (Norway) — none of which compete directly in Sweden's market.

## Expansion Path

The natural geographic expansion from Sweden is to other Scandinavian markets (Norway, Denmark, Finland) which share similar public healthcare system structures, collective bargaining complexity, and workforce shortage dynamics. Beyond Scandinavia, the UK's NHS — the world's largest single healthcare employer, also public-sector and collective bargaining–constrained — represents a major expansion opportunity where the same compliance-focused scheduling approach would apply.

Product expansion into adjacent workforce management capabilities — time tracking integration, payroll processing, credentialing management (ensuring nurses have up-to-date certifications for specific shift types), and staff engagement surveys — would increase platform stickiness and revenue per customer. The shift bank concept is also potentially expandable to an inter-organization marketplace where multiple healthcare organizations in a region share pool staff, increasing the labor supply available to each.

## What Is Missing from Public Data

Revenue, ARR, and customer count are not disclosed. The specific markets beyond Sweden where Bemlo operates (if any) are not specified. The performance of the AI scheduling relative to manual scheduling — quantified in terms of agency cost reduction, manager time saved, or preference satisfaction rate — is not published. Funding beyond the YC batch is not disclosed. The competitive position relative to Quinyx (the primary Swedish incumbent) is not addressed publicly.

## Founder Interview Questions

1. What is your current ARR, customer count, and the distribution of customers between hospital systems, nursing homes, and home care agencies in Scandinavia?

2. Quinyx is the established Swedish workforce management software company — in competitive evaluations, what specifically causes customers to choose Bemlo over Quinyx, and what is your win rate in head-to-head comparisons?

3. The AI schedule generation is the core technical claim — what constraint satisfaction approach do you use, and what is the measurable improvement in schedule quality (preference fulfillment rate, rule violations) compared to manual scheduling?

4. Agency staffing cost reduction is the primary ROI story — do you have quantified data from existing customers on how much agency spend Bemlo has reduced, and what is the typical payback period on the software investment?

5. Swedish public healthcare procurement often involves formal tenders — what does your typical sales cycle look like, and have you won any large regional health authority contracts?

6. What is your geographic expansion plan — which markets are next after Sweden, and what is the adaptation required for Norwegian or Danish collective bargaining agreements?

7. Employee preference scheduling is a retention pitch — do you have any data on whether facilities using Bemlo see measurable improvement in nurse retention or satisfaction scores?

8. The shift bank concept (permanent staff can pick up extra shifts) depends on staff willingness to work beyond their standard hours — how active is this feature in practice, and what percentage of open shifts are filled by shift bank versus agency escalation on average?

9. You have 13 employees — what is the headcount split between engineering (building the AI and platform), sales, and customer success, and what is your current CAC and LTV profile?

10. The healthcare worker shortage is a structural demographic problem in Scandinavia — how does this create a durable tailwind for Bemlo's business, and what happens to the demand for scheduling tools if the workforce shortage eases?
