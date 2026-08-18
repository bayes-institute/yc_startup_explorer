# Modus - Investment Memo

**Batch:** S24 | **Location:** Austin, TX | **Team:** 3 | **YC Partner:** Garry Tan
**Tagline:** Unlock revenue per employee with AI-powered headcount management
**Website:** himodus.com

---

## 1. Industry Reality and Underlying Pain

Revenue organizations at scaling technology companies routinely misallocate their single largest cost line: headcount. Static annual headcount planning treats employee count as a proxy for output -- if the company had 80 account executives and now has 95, leadership assumes a proportional capacity increase. This is false. True selling power is a function of ramp maturity, tenure cohort, attrition rate, time-to-fill, territory design, and enablement quality. The data required to model capacity correctly lives in disconnected systems -- the HRIS tracks headcount events, the ATS tracks hiring pipeline, the CRM tracks quota attainment -- none of which communicate automatically.

The operational result is that RevOps, Finance, and HR conduct separate planning processes using separate assumptions, spending weeks in spreadsheet reconciliation that is stale by the time it reaches leadership. Companies routinely discover mid-quarter that they are 15-20% below effective capacity even though above headcount targets, because reps are still ramping, territories sit open after attrition, and internal transfers reset the ramp clock. A single quarter of degraded capacity translates to millions in missed quota. The problem intensifies after IPO, when investor expectations punish both over-hiring and under-capacity.

## 2. Why This Problem Deserves a Company Now

Three forces have converged. First, the macro environment from 2022 onward punished over-hiring dramatically, creating permanent CFO-level attention to revenue per employee. Companies that did 2021-era growth hiring and then conducted mass layoffs now have boards demanding disciplined headcount efficiency as a standing board metric. Second, HRIS and ATS APIs have matured to the point where a small team can integrate Workday, Greenhouse, Lever, and Salesforce into a unified model without building custom ETL per customer. Third, LLMs have unlocked natural language querying and AI-driven anomaly detection across workforce data -- functionality requiring a dedicated data science team per customer just six years ago.

The Workday Partner Network membership signals that Modus is embedding itself at the system-of-record level for enterprise HR data, creating a distribution channel inside Workday's enterprise customer base.

## 3. What Customers Did Before

Before Modus, revenue planning teams had four options, all inadequate. They built bespoke Excel or Google Sheets models requiring a dedicated RevOps analyst to maintain that broke whenever someone added a column. They used enterprise planning tools like Anaplan or Pigment -- flexible but requiring months of implementation and producing static snapshots. They purchased HRIS analytics modules from Workday or SuccessFactors -- excellent at reporting past events but incapable of projecting forward capacity. Or they hired fractional consultants to rebuild the spreadsheet model every six months. In every case, the output was a frozen plan that diverged from reality within weeks.
## 4. Product Mechanics

Modus connects to the customer HRIS (e.g., Workday, BambooHR), ATS (e.g., Greenhouse, Lever), and potentially CRM. It ingests headcount events -- hires, departures, transfers, promotions -- and combines them with role-level ramp curves, territory assignments, and quota expectations to compute a running effective capacity model described as ramped-rep equivalents. The system delivers a rolling capacity forecast that updates as real-world events occur. Leaders detect deterioration signals -- attrition clustering in a cohort, hiring velocity slowing in a region, ramp underperformance versus benchmark -- before those signals become quarterly misses. The product supports scenario modeling across expected, risk, and growth cases. Blog content and site positioning frame Modus as an early warning system for the salesforce, flagging when individual rep performance trends toward attrition or underperformance 30-60 days before it manifests.

## 5. Key Wedge and Differentiation

The founding insight is architectural: treating attrition and ramp as continuous planning inputs rather than periodic events. HRIS systems record events; they do not project capacity recovery timelines. ATS tools optimize time-to-hire; they do not model the productivity gap between an open seat and a fully ramped replacement. Modus's wedge is the unified data model connecting these systems, expressing their combined state as a single capacity number leaders interrogate in real time.

Garry Tan's involvement as YC group partner adds credibility for enterprise sales to technical buyers. The Workday Partner Network membership creates a meaningful distribution moat -- Modus can be discovered and credentialed inside a partner directory that large companies' procurement teams trust.

## 6. Customer Profile

Primary buyer: VP of Revenue Operations, VP of Sales, or Chief Revenue Officer at a technology company between 100 and 2,000 employees with a structured sales motion (quota-carrying AEs, SDR teams, segment-specific overlays). Secondary budget holder: CFO or VP Finance. The founding team's experience at HashiCorp -- scaling from 100 to 2,500 employees through IPO -- provides direct access to this buyer profile and credibility in selling to pre-IPO and recently public SaaS companies. Companies in Series B through public-company stage with 50+ quota-carrying reps are the addressable initial sweet spot.

## 7. Business Model and Pricing

No public pricing is available. The likely model is a SaaS subscription priced per employee or per seat under management, with an enterprise tier for large organizations requiring custom HRIS integrations. A plausible SMB range is $2,000-5,000 per month; enterprise accounts could justify $50,000-150,000 ARR. The Workday partnership suggests an enterprise-first motion may emerge, with implementation services as a separate revenue line. Once integrated, switching costs are high: changing the system of record for capacity planning requires rebuilding the data model from scratch.

## 8. Competitive Landscape

Direct competitors include Anaplan and Pigment -- flexible but expensive, slow to implement, and not purpose-built for revenue capacity. Mosaic addresses financial modeling but not workforce-level capacity granularity. Workday has workforce analytics modules but they are retrospective, not forward-looking. Clari and Gong address pipeline and rep performance but do not integrate hiring and capacity data. No well-funded pure-play competitor is visible in the revenue capacity planning segment, suggesting either a greenfield opportunity or a space where the problem has been solved in-house at large companies and not yet productized.

The primary risk is that Workday or Salesforce builds this capability natively. Modus's defense is specialization speed, cross-system data integration, and the depth of its capacity modeling algorithms versus what a platform add-on would deliver.
## 9. Expansion Path

Natural expansion vectors: (1) Extend from sales-specific capacity to full-company headcount intelligence, covering engineering, product, and G&A organizations. (2) Add predictive attrition scoring using behavioral signals from HRIS and performance systems, creating an early-warning product that HR buyers value. (3) Build compensation benchmarking into the capacity model, allowing companies to model the productivity impact of comp structure changes. (4) Expand internationally as Workday's partner network spans global enterprises. The founding team's Deloitte ERP implementation background provides a playbook for landing in large enterprise accounts and expanding scope over multi-year engagement cycles.

## 10. What Is Missing from Public Data

The most important unknown is ARR and customer count. With three team members and an S24 batch date, the company is likely in early revenue. It is unclear whether the product's positioning as headcount management has genuinely landed with buyers or whether the implicit pivot toward sales capacity planning is the sharper go-to-market hypothesis. The Workday partnership's commercial terms are unknown -- whether it generates leads, co-sells, or simply provides a technical certification. The founding team lists only Lin Ling publicly (co-founders Chris and Amar are mentioned in the description but absent from the YC profile), which raises questions about team completeness.

## 11. Founder Interview Questions

1. The YC description mentions Chris and Amar as co-founders but they do not appear in the public profile -- who are they, what are their backgrounds, and what equity do they hold in the company?
2. How do you define effective capacity in your model, and what is the single most important variable determining whether a customer's capacity forecast is accurate within 10% of reality?
3. You joined the Workday Partner Network -- what does that practically mean for your pipeline, and how many inbound leads has it generated to date?
4. Your blog content is almost entirely focused on sales capacity and revenue organizations, but your original tagline was about general headcount management. Which buyer are you actually optimizing the product for, and why?
5. What is the median time from first conversation to signed contract for your current customers, and what objection kills the most deals?
6. How do you handle customers who have poor data hygiene in their HRIS -- which is most companies -- and what percentage of your onboarding effort is data cleanup versus product configuration?
7. Anaplan and Pigment both failed to dominate this space despite large funding rounds. What specifically is different about your architecture or go-to-market that avoids their failure modes?
8. What does detect, inspect, and correct mean in practice -- what actions does a leader actually take inside Modus versus exporting data back to a spreadsheet?
9. If a competitor at Workday or Salesforce built a native capacity planning module tomorrow, what is the defensible moat you would point to in 18 months?
10. What is your current burn rate, how many months of runway do you have, and what milestones will you need to hit to raise a seed round on favorable terms?