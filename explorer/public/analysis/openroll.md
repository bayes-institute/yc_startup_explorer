# Investment Memo: Openroll (YC F25)

Tagline: The AI workforce for People and Finance teams
Batch: Fall 2025 | Status: Active | Team: 4 | Location: Stockholm, Sweden
Founded: 2024 | YC Partner: Aaron Epstein
Website: openroll.com

---

## 1. Industry Reality and Underlying Pain

Compensation, headcount planning, and budgeting are three of the highest-stakes operational functions inside any company. Together they control the largest line item in most enterprise P&Ls -- people cost typically represents 60 to 80 percent of operating expense for knowledge-intensive businesses -- and they sit at the intersection of strategy, finance, HR, and legal compliance. Despite their importance, these functions are managed almost universally using spreadsheets, manual data pulls from disconnected systems, and recurring analyst time spent on work that is largely mechanical.

The specific pain is not that spreadsheets are slow -- it is that spreadsheets break at scale and lack auditability. When a compensation review involves 500 employees across 12 business units with five levels of approval and three data sources (HRIS, payroll, market data), the process becomes an orchestration nightmare. Files get emailed around, formulas break, versions diverge, and the final output is an Excel file that no regulator or auditor could trace back to its inputs.

Meanwhile, the strategic decisions that depend on this data -- where to hire, how to set pay bands, whether the company is under or over budget on headcount -- are made too slowly because the analytical foundation takes too long to assemble.

---

## 2. Why This Problem Deserves a Company Now

Three factors have created the conditions for an AI-native compensation and headcount platform to break through.

First, AI agents are genuinely capable of performing the mechanical work that consumes 80 percent of compensation team time: pulling actuals from the HRIS, running merit increase calculations across a population, flagging employees outside band, building manager-facing decks. These tasks are well-defined, rule-based, and data-intensive -- exactly where LLM-powered agents excel.

Second, the category is underserved by existing software. Legacy compensation platforms (Workday, SAP SuccessFactors) treat compensation as a module inside broader HR suites -- functional but not designed for the operational rigor and speed that modern companies require. Purpose-built platforms (CompTrak, Pave, Radford) offer benchmarking and band-setting but do not automate the execution layer. No one has built a platform that combines real-time data connectivity, agentic automation, and full auditability in one system.

Third, compensation has become a board-level topic. Pay equity legislation (EU Pay Transparency Directive effective 2026, UK gender pay gap reporting, California pay disclosure requirements), market compensation volatility, and the rise of remote work have all elevated the strategic importance and regulatory scrutiny of compensation data. Companies need faster, more defensible processes.

---

## 3. What Customers Did Before

People and Finance teams managing compensation and headcount used a combination of tools. Excel and Google Sheets dominated -- powerful for analysts who know them well, but fundamentally unscalable; formulas break, version control fails, multi-person collaboration creates errors, and audit trails are impossible to reconstruct. Teams pull data from Workday, BambooHR, or similar systems, dump it into Excel, and begin the manual analysis process. The export is immediately stale. Compensation-specific SaaS (Pave, Radford, Levels.fyi) is primarily used for market benchmarking and band-setting, not for the operational execution layer. Finance tools (Pigment, Mosaic, Adaptive) are strong for financial planning and budgeting but not built for the people-data layer -- they know headcount as a cost, not as individual compensation records. For major processes like annual compensation reviews, companies hire consultants or dedicate multiple FTEs to what is fundamentally a data reconciliation and calculation task.

Per Openroll own framing: compensation teams spend roughly 80 percent of their time on execution (pulling data, reconciling files, running merit math, fielding manager questions, building decks) and 20 percent on strategy. The product is designed to invert that ratio.

---

## 4. Product Mechanics

Openroll is a connected workspace for People and Finance operations, organized around four core workflows.

Compensation Reviews: Structured workflows for setting and reviewing salary bands, individual salary adjustments, and merit decisions. The system handles the calculation layer (merit math across a population, band alignment checks, equity adjustment recommendations) and the approval routing. Claims to compress weeks of work into hours.

Headcount Planning: Live headcount view against plan, with variance analysis down to team, manager, and individual level. Forecasts hiring costs and tracks actuals in real time. Connects to ATS data for pipeline visibility.

Pay Strategy: Real-time monitoring of compensation alignment against defined pay strategy. Alerts when misalignments appear -- e.g., when a specific role cohort drifts outside the intended percentile positioning relative to market.

Actuals vs. Budget: Finance-facing view that tracks people cost actuals against approved headcount budget, with instant drill-down to understand what is driving variance.

AI layer: Natural language querying across all company people data. The system answers in real time with full visibility into how values are derived.

Automation (Less repetition): Users can show Openroll how a recurring task is done once, and it will run it automatically thereafter. This is the agent layer -- the system learns workflows and executes them.

System connectivity: Connects to ERP, HRIS, ATS, and financial systems. This integration layer is the technical foundation -- without it, the platform cannot operate on live data.

Security: SOC 2 Type II certified, ISO 27001 certified, GDPR compliant, no training on customer data. Notable customers referenced: Notion (Head of Total Rewards), Flock Safety (Head of Total Rewards), Viaplay Group (company-wide rollout), Truecaller, Marshall, Hebbia, and OMG.

---

## 5. Key Wedge and Differentiation

The wedge is compensation as the entry point into the People and Finance operational data layer. Compensation reviews are a recurring, high-stakes, painful process that occurs at most companies 1 to 2 times per year. Winning the compensation review workflow gives Openroll access to the most sensitive and complete people data in the company -- salary, performance, level, location, manager -- which becomes the foundation for every other people analytics and planning function.

Key differentiators: Full auditability -- every value has a traceable derivation; this is the capability that spreadsheets fundamentally cannot provide and that regulators (EU Pay Transparency, pay equity audits) increasingly require. Agentic automation with human oversight -- the show-it-once, runs-forever automation model is more sophisticated than traditional workflow automation. European founding team with enterprise pedigree -- Stockholm-based, with Mattias Lindell background at Swedbank (multi-billion procurement projects) providing direct credibility with European enterprise buyers where the EU Pay Transparency Directive creates immediate urgency. Enterprise references at credible companies -- Notion, Flock Safety, and Viaplay Group are real companies with real compensation complexity.

---

## 6. Customer Profile

Primary buyer: Head of Total Rewards, Chief People Officer, or VP People Operations at a growth-stage company (Series B through pre-IPO, 200 to 5,000 employees) where compensation complexity has outgrown spreadsheets but the team is too lean to hire a full-time compensation analyst team.

Secondary buyer: CFO or VP Finance at the same companies -- when the platform is framed around headcount cost visibility and actuals vs. budget, it becomes a finance tool as much as an HR tool.

Ideal customer characteristics: rapid headcount growth (compensation processes changing frequently), multi-country or multi-entity structure (adds complexity that breaks Excel), facing pay transparency requirements (EU, UK, California, New York), lean People function (high leverage from automation).

Evidence from existing customers: Notion (AI company, lean Total Rewards team), Flock Safety (fast-scaling US company), Viaplay Group (multi-country European media company) -- validates the thesis across geographies and company types.

---

## 7. Business Model and Pricing

Pricing is not publicly disclosed. Based on product positioning and comparable enterprise HR SaaS, the likely model is seat-based or employee-count-based SaaS with annual contracts. Given the enterprise buyer and sensitive data, deals likely require procurement cycles.

Comparable pricing benchmarks: Pave (compensation benchmarking) charges 25K to 150K USD ACV for similar-sized companies. Pigment (people/financial planning) charges 50K to 500K USD ACV. Openroll likely prices in the 20K to 100K USD ACV range at current stage, with expansion driven by additional modules (adding Finance/Budget to an initial People purchase, or expanding from compensation review to full headcount planning).

The customer base referenced -- Notion, Flock Safety, Viaplay, Truecaller, Marshall, Hebbia, OMG -- if genuinely paying, suggests meaningful early revenue for a Fall 2025 batch company. At F25 with SOC 2 Type II and ISO 27001, multiple enterprise customers, and conference presence (SHRM26, HR Tech), Openroll is moving faster than typical early-stage enterprise HR SaaS.

---

## 8. Competitive Landscape

Legacy compensation platforms embedded in HRIS: Workday Compensation Module and SAP SuccessFactors are functional but clunky, expensive, slow to implement, and not designed for the speed and analytical depth modern teams need.

Compensation benchmarking tools: Pave, Radford (Aon), and Levels.fyi are strong on market data and band-setting; they do not automate the execution layer or connect to operational systems for real-time tracking.

People analytics platforms: Visier and OneModel are strong on workforce analytics but not compensation-workflow focused; primarily data visualization and reporting.

Financial planning tools with people modules: Pigment, Mosaic, and Adaptive excel at financial modeling but treat people as cost rather than individuals; they lack the HR-system depth.

Openroll clearest gap in the market: No well-funded, proven platform has combined real-time operational data connectivity, agentic automation of compensation workflows, and full auditability in a purpose-built product. This is genuinely a white space at the intersection of HR and Finance.

---

## 9. Expansion Path

Near-term product depth: Complete the compensation lifecycle -- add annual equity refresh workflows, offer letter generation, comp approval routing with policy enforcement.

Finance module expansion: Once embedded in compensation, the natural expansion is deeper financial planning integration -- turning Openroll into the system of record for people cost forecasting, which currently lives in Pigment, Adaptive, or Excel. This dramatically increases ACV.

EU expansion (immediate opportunity): The EU Pay Transparency Directive requires companies with 100-plus employees to report on gender pay gaps starting June 2026, with specific requirements around band transparency and audit trails. Stockholm origin and GDPR compliance positions Openroll perfectly.

Upmarket: From Series B companies to pre-IPO and recently public companies, where compensation complexity is highest and the regulatory exposure (proxy statement disclosures, pay equity audits, SEC reporting) is most acute. These are the highest ACV accounts.

Manager-facing layer: Expanding beyond the compensation team to give line managers self-service access to their team compensation standing, headcount budget, and hiring plan. This would make Openroll a daily-use tool for hundreds of people within a single enterprise customer, dramatically increasing stickiness.

---

## 10. What Is Missing from Public Data

No ARR is disclosed. Given F25 batch and the enterprise customer list, understanding current ARR and ACV would be critical to sizing the business. Implementation timeline and complexity is unknown: how long does it take to onboard a new customer by connecting to their HRIS, ERP, and ATS? This is a key variable in sales velocity and gross margin. AI reliability in compensation calculations is a critical question -- compensation math errors are high-stakes and potentially legally consequential, and how Openroll handles edge cases, exceptions, and calculation disputes is unclear. The company is too young to have meaningful retention data. Given the EU Pay Transparency Directive deadline of June 2026 has now passed (current date: August 2026), it is unclear whether Openroll built specific compliance reporting for it and whether they captured meaningful revenue from that deadline.

---

## 11. Founder Interview Questions

1. The EU Pay Transparency Directive deadline was June 2026 -- one month ago. Did you build specific product capabilities for it, and did you see meaningful inbound from European companies facing that deadline? How did it go?

2. Mattias, you have a Finance background (MSc Finance, Swedbank multi-billion procurement) rather than HR. How does that shape your product perspective -- are you building this more as a Finance tool or an HR tool, and does that framing change in different customer conversations?

3. When you say Openroll learns a recurring workflow by watching it done once and then runs it automatically -- walk me through a concrete example of how that actually works technically. What happens when the underlying data changes in a way the agent has not seen before?

4. Notion, Flock Safety, and Viaplay are impressive early customers -- but they span very different geographies, sizes, and industries. What is the common thread in why each of them chose Openroll over alternatives?

5. Compensation data is among the most sensitive data a company holds. What happens when an Openroll calculation is wrong -- say, a merit increase is calculated incorrectly for 50 employees? What is the error rate on AI-generated calculations, and what is your liability framework?

6. Your competitive positioning against Pave, Radford, and similar tools seems to be on the execution layer rather than the benchmarking/market-data layer. Do you plan to build proprietary market compensation data, or will you always rely on customers bringing their own benchmarks?

7. Porsev, as CTO -- what is the hardest technical problem in building Openroll? Is it the system integration layer (connecting to every HRIS and ERP), the AI reliability problem, or something else?

8. Your SHRM26 presence and Silicon Valley Compensation Association sponsorship suggest you are building an in-person enterprise sales motion. What does your sales cycle look like -- length, number of stakeholders, who signs the contract?

9. How do you think about the risk that Workday or SAP builds a more capable AI layer on top of their existing HRIS and compensation modules -- given they already have the data and the enterprise relationships?

10. If you had to pick one thing to be true in three years that would make Openroll a billion-dollar company, what would it be -- is it category dominance in compensation, expansion into full People and Finance planning, or something else entirely?
