# Aleph -- VC Analyst Investment Memo

**YC Batch:** S21 | **Location:** New York City, NY | **Category:** FP&A, Finance Software, SaaS
**Team:** 30 | **Founded:** 2020 | **Website:** getaleph.com
**Data Confidence:** High -- multiple funding announcements, detailed website, platform pages crawled

---

## Industry Reality and Underlying Pain

Financial Planning and Analysis is the function most critical to a company managing its growth, and also the function most systematically underserved by software. The standard FP&A workflow at a growth-stage or mid-market company is a painful cycle: extract data from the ERP (NetSuite, QuickBooks), pull from the CRM (Salesforce), grab payroll from ADP or Gusto, download actuals from the data warehouse, and then stitch it all together in Excel or Google Sheets. This process is repeated monthly, often taking the finance team several days just to reconcile the data before any analysis can begin. The spreadsheet is then shared as a static file that is outdated the moment it is sent.

The pain compounds as companies grow. At Series B stage, finance teams typically have 2-4 people managing budgeting for a 50-200 person company with multiple cost centers, revenue streams, and geographic entities. Each planning cycle -- annual budget, quarterly reforecast, ad hoc scenario analysis -- requires rebuilding the same model from scratch, or maintaining a fragile network of VLOOKUP formulas and manual copy-paste operations. Version control is non-existent; the email chain titled Q3 Budget FINAL v7 REALLY FINAL is universally recognized.

The deeper problem is that the data is never truly live. By the time a CFO presents the monthly financials to the board, the numbers are already 2-3 weeks old. The ability to answer a CEO question like what happens to our runway if we hire 10 engineers next quarter requires either a re-run of the model (taking hours) or an educated guess. FP&A teams are spending 70-80% of their time on data wrangling and report assembly, leaving perhaps 20-30% for the actual analysis and strategic insight that justifies the function.

## Why This Problem Deserves a Company Now

Aleph was founded in 2020 and launched in the S21 batch, at a moment when the combination of API-driven finance tools (modern ERPs, payment processors, data warehouses with REST APIs) and mature cloud infrastructure made it technically feasible to build a real-time data consolidation layer on top of fragmented finance systems. The 150+ integrations Aleph has built represent this API maturity -- almost every system a finance team uses now has a usable API that did not exist 10 years ago.

The AI acceleration post-2022 added a new dimension. Aleph raised a $29M Series B in September 2025 explicitly positioning itself as AI-native FP&A -- suggesting that language model capabilities are now being applied to automate report generation, anomaly detection, and natural language querying of financial data. This positions Aleph not just as a data consolidation tool but as a platform that can begin automating the analytical work that currently requires a finance professional to perform manually.

The competitive timing is also favorable: Anaplan and Adaptive Insights (Workday) are the incumbent enterprise FP&A platforms but they are expensive, slow to implement (6-18 months), and require dedicated administrators. The mid-market between spreadsheets and enterprise FP&A was underserved at the time Aleph launched.

## What Customers Did Before

Before Aleph, mid-market finance teams had three options. First, pure spreadsheets: fully custom Excel or Google Sheets models with manual data pulls, maximum flexibility, maximum operational pain. Second, BI tools (Looker, Tableau, Power BI): great for visualization and dashboards but not built for the two-way planning and scenario modeling that FP&A requires -- you cannot write a Looker look to reforecast your headcount plan. Third, enterprise FP&A platforms (Anaplan, Adaptive Insights, Vena): powerful but priced at $100K+ per year and requiring 6-18 month implementations that small finance teams could not absorb.

The practical result was that most companies between $5M and $100M in revenue ran their financial planning on Google Sheets with manual data exports, accepting the operational cost of keeping those sheets current as the tax for having financial visibility.

## Product Mechanics

Aleph works by connecting to a company's existing financial data sources through pre-built integrations (150+ as of the website) -- ERPs, CRMs, HRIS systems, data warehouses, and payment processors. Once connected, Aleph creates a synchronized data layer that keeps the financial model current in real time without manual exports. Finance teams then work in their existing spreadsheet environment (Excel or Google Sheets) through Aleph add-ins, meaning the tool meets users where they already work rather than forcing migration to a new interface.

On top of the synchronized data layer, Aleph provides no-code dashboards for sharing financial metrics with stakeholders, headcount planning tools that connect to HR systems, and scenario modeling capabilities. The platform overview page describes features including Data Consolidation and Transformations, Excel and Google Sheets Add-Ins, Dashboards and Data Visualizations, and Security and Compliance with fine-grained permissions and audit logs. The Series B announcement in September 2025 explicitly positions Aleph as AI-native FP&A, suggesting generative AI capabilities have been added to the analysis and reporting layer.

The implementation is described as the fastest-to-implement in the market -- a meaningful differentiator given that finance teams at this size have neither the IT resources nor the patience for a months-long implementation project.

## Key Wedge and Differentiation

The primary wedge is the spreadsheet-native experience: rather than asking finance teams to abandon Excel or Google Sheets and learn a new interface, Aleph extends the existing spreadsheet with live data, removing the manual refresh burden while preserving the flexibility that spreadsheets uniquely offer. This is a philosophically different approach from Anaplan or Adaptive Insights, which require users to work inside the platform modeling environment.

The 90% trial-to-customer conversion rate cited in the YC profile is a strong signal that the product quickly demonstrates value. The metric suggests that once a finance team sees live data flowing into their existing model, the value proposition is immediately apparent. The integration breadth (150+ connectors) reduces the friction of connecting new data sources and creates defensibility -- once a company's financial data is flowing through Aleph and the team has built models on top of it, migration cost is high.

## Customer Profile

The buyer is the VP Finance or CFO at a growth-stage or mid-market company, typically Series B through pre-IPO with 50-500 employees. The user is the FP&A analyst or financial controller who runs the budgeting and reporting models. The evaluation is typically triggered by the pain of the monthly close process or a specific event -- a new CFO joining, an upcoming fundraise requiring clean financial models, or a board request for more frequent reporting.

## Business Model and Pricing

Aleph is a SaaS business with subscription pricing. Pricing is not publicly listed. Based on competitive positioning, pricing is likely in the range of $1,500-$5,000 per month for mid-market customers (inferred from market comps with Mosaic, Pigment, and similar tools). The company has raised approximately $46M total (Series A of $16.7M in October 2023, Series B of $29M in September 2025), suggesting meaningful revenue traction to justify the Series B raise.

## Competitive Landscape

At the enterprise end, Anaplan and Workday Adaptive Planning are the incumbents with high price points and complex implementations. In the mid-market, Aleph competes most directly with Mosaic (well-funded, similar positioning), Pigment (European, broader planning use cases), Drivetrain, and Datarails. The spreadsheet-native approach is shared with Datarails, though Aleph broader integration breadth and AI-native positioning are differentiators. Google Sheets and Excel with manual processes remain the de facto alternative for companies that have not made a dedicated FP&A purchase.

## Expansion Path

From the FP&A wedge, the logical expansion is deeper into the CFO stack: cash flow forecasting, accounts payable and receivable analytics, revenue operations analytics, and ultimately treasury management. The data consolidation layer Aleph has built becomes more valuable the more financial data flows through it. The AI-native positioning creates an opportunity to automate more of the analytical workflow itself -- generating commentary on financial performance, flagging anomalies, and drafting board presentations rather than just providing the data.

## What Is Missing from Public Data

Key unknowns include: current ARR and growth rate, customer count and churn rate, average contract value, and what specifically the AI-native capabilities include beyond data consolidation. The Series B announcement from September 2025 is recent and specific AI features have not been detailed in public materials. The 90% trial-to-customer conversion is a remarkable claim that warrants independent verification.

## Founder Interview Questions

1. The 90% trial-to-customer conversion rate is exceptional -- what does the trial experience look like, and at what point in the trial do customers commit?
2. What is your current ARR and growth rate year-over-year, and how has growth trended since the Series A in October 2023?
3. Mosaic and Pigment have raised significantly more capital -- where do you win against each of them, and where do you lose deals?
4. The Series B was explicitly AI-native FP&A -- what specific AI capabilities are live today versus on the roadmap, and which has shown the clearest customer value?
5. What is your average implementation time from signed contract to first customer using Aleph for their monthly close?
6. What is your net revenue retention (NRR), and what are the primary drivers of expansion within existing customers?
7. The spreadsheet-native approach means Aleph is always a layer above the data -- how do you handle cases where a customer builds complex logic in their Excel model that creates data integrity issues?
8. What is your current customer count, and what is the distribution by company size and vertical?
9. How does Aleph handle multi-entity consolidation for companies with subsidiaries in multiple countries or currencies?
10. Given that Workday Adaptive Planning and Anaplan are moving down-market and have strong ERP partnership distribution, how do you defend your mid-market position?
