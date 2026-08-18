# Investment Memo: Glide (YC W19)

**Company:** Glide (GlideOS)
**Batch:** Winter 2019
**Website:** https://www.glideapps.com
**Location:** San Francisco, CA
**Team Size:** 46
**Status:** Active
**Funding:** $20M Series A (April 2022)

---

## 1. Industry Reality and Underlying Pain

The internal business software market is enormous and almost entirely underserved for the long tail of companies. For decades, building a custom internal app required professional developers, months of work, significant budget, and ongoing maintenance. The result: most operational workflows lived in spreadsheets. Estimates suggest over 750 million people worldwide use spreadsheets as operational databases -- tracking field inventory, managing customer data, routing service requests, running approval workflows. Spreadsheets work up to a point, but they break down at scale: no access controls, no mobile-first experience, no real-time collaboration on structured data, no automation triggers, no audit trails.

The no-code movement of the 2015-2020 era tried to address this gap, but most tools required either technical thinking (data modeling, relational schema design, formula logic) or locked users into rigid templates. Enterprise software from Salesforce or ServiceNow costs hundreds of thousands of dollars per year and requires IT involvement. The mid-market -- companies with 50 to 5,000 employees -- is stuck in the middle: too large to operate purely on spreadsheets, too small or too operationally diverse to afford enterprise suites for every workflow.

With the emergence of capable generative AI in 2022-2023, translating natural-language intent directly into functional software became technically plausible for the first time. This shifts the bottleneck from "can it be built" to "who should build it," opening a legitimate path to business-user-driven app creation without compromising on quality or security.

---

## 2. Why This Problem Deserves a Company Now

Three forces converged to make this moment right for Glide specifically.

First, AI coding maturity reached the point where prompt-to-app generation is viable. Prior generations of AI-assist were autocomplete. Current models can understand schema, generate authenticated data-bound UIs, write business logic, and handle edge cases with minimal handholding. This is the enabling technology Glide was waiting for.

Second, the enterprise appetite for internal tooling automation has accelerated post-2020. Remote and hybrid work exposed the brittleness of spreadsheet-based workflows. Operations teams now have explicit mandates to modernize tooling without waiting in multi-year IT queues.

Third, the consumerization of developer expectations -- driven by Figma, Notion, and Linear -- has trained non-technical employees to expect beautiful, responsive software. An internal app that looks like a 2005 SharePoint form will not be adopted. Glide's design-first DNA positions it to clear this bar.

---

## 3. What Customers Did Before

Before Glide, a team with an operational spreadsheet problem had three paths:

- **Outsource to IT or an agency:** Multi-month timelines, $50K-$200K project costs, rigid specs, and no ownership. The resulting app is often outdated before launch.
- **Use off-the-shelf SaaS:** Tools like Airtable, Monday.com, or Notion are better than spreadsheets but impose their own data model and UI paradigm. They rarely fit the specific workflow of a niche operations team.
- **Stay in spreadsheets:** The overwhelming default. Spreadsheets with shared access, color-coded rows, and manual email handoffs.

Some power users built apps in Bubble, AppSheet, or Microsoft Power Apps -- but these tools have steep learning curves, require logical/relational thinking, and tend to produce brittle apps when maintained by non-developers.

---

## 4. Product Mechanics

Glide's core workflow is: ingest data (spreadsheet, prompt, or existing file) generate app skeleton via AI customize via a visual editor deploy with authentication and access controls.

GlideOS, the current product positioning, leans into the AI-first narrative: users drop a spreadsheet or describe their business process in natural language, and the system generates a functional internal app. The AI handles schema inference, field mapping, UI component selection, and basic business logic.

The platform handles the infrastructure stack -- hosting, authentication, database sync, deployment -- so the end user never touches a server. This eliminates the most painful parts of the SDLC for non-technical builders: security reviews, access management, and environment parity.

Collaboration is built in: multiple team members can co-edit and co-own apps, which is important for adoption in operations teams where no single person should be the bottleneck.

---

## 5. Key Wedge and Differentiation

Glide's wedge is its spreadsheet-native entry point. Unlike competitors that start with a blank canvas or a database schema, Glide meets users where they already live. An ops manager running logistics on Google Sheets can drop their sheet in and have a functioning app in minutes. This dramatically reduces the time-to-value hurdle that kills adoption in tools requiring upfront configuration.

The AI layer is now Glide's primary differentiation. By integrating generative UI construction with a company's existing data, Glide bypasses the most painful parts of competing tools: learning the data model, wiring components to data sources, configuring auth. The positioning as "the operating system for your business" signals a land-and-expand motion -- start with one spreadsheet, expand to all operational data.

The founders' background -- all three were early employees at Xamarin (mobile developer tools, acquired by Microsoft in 2016) -- gives Glide technical credibility in building developer-grade infrastructure with a consumer-grade UX.

---

## 6. Customer Profile

Primary buyer: **Operations and business teams at companies with 50-5,000 employees** -- field service, logistics, HR ops, sales ops, customer success, healthcare administration. These teams share one trait: they own a workflow-critical spreadsheet that has grown too complex to manage safely.

Secondary buyer: **IT-adjacent power users** who want to build internal tools without going through a formal development cycle.

The ideal customer is a mid-market or SMB company where the operations lead has business credibility to procure software but no engineering headcount. Verticals with heavy field operations -- construction, facilities management, healthcare, field sales -- tend to have the highest density of spreadsheet-managed workflows.

---

## 7. Business Model and Pricing

Glide operates on a SaaS subscription model. Pricing tiers segment by usage volume, number of apps, number of users, and data row limits. Enterprise plans include SSO, advanced access controls, and audit logs.

The growth motion is classic product-led growth (PLG) to enterprise land-and-expand. Individual users or small teams start on free or low-cost plans; successful internal apps spread within organizations and trigger upgrades to team or business plans.

The AI features likely carry usage-based components (compute costs for generation, AI agent calls), adding a consumption layer on top of seat-based subscription. This contributes to net revenue retention if usage scales with business activity.

---

## 8. Competitive Landscape

Glide operates in a crowded space, but the competitive set fragments across dimensions:

- **Low-code for internal tools:** Retool, Internal.io, Airplane -- technically capable, require developer involvement, not aimed at business users
- **No-code app builders:** Bubble, Webflow -- primarily external-facing, too complex for ops teams
- **Spreadsheet-adjacent:** Airtable, Notion, Coda -- better than sheets but impose their own paradigm, not genuine app-builders
- **Enterprise no-code:** Microsoft Power Apps, Google AppSheet -- deeply integrated with respective ecosystems but complex to configure and poor UX by default
- **AI app generation:** Softr, Toddle -- nascent competitors using LLMs to generate apps

Glide's relative strength is the combination of design quality, spreadsheet-native entry, and AI generation maturity. Its relative risk is that every large platform (Google, Microsoft, Salesforce) has strategic incentive to close this gap.

---

## 9. Expansion Path

The natural expansion trajectory runs through several layers:

- **Horizontal workflow breadth:** From one operational app to all internal tools across departments. The "operating system" positioning signals this intent explicitly.
- **Data integration depth:** Connecting to more data sources beyond spreadsheets -- SQL databases, APIs, Salesforce, ERP systems -- broadens TAM to IT-managed data.
- **AI agent layer:** Moving beyond app generation to operational AI agents that take actions on behalf of users within those apps (approve requests, send notifications, update records).
- **Verticalization:** Purpose-built templates and workflows for specific industries (construction, healthcare, logistics) accelerate land-and-expand.
- **Marketplace:** A template or component marketplace where Glide and third-party builders sell pre-built apps could generate platform revenue and accelerate adoption.

---

## 10. What Is Missing from Public Data

- Current ARR and MRR trajectory post-Series A (2022 round was over 3 years ago with no disclosed follow-on)
- Net revenue retention (NRR) -- critical signal for whether apps expand within organizations
- Breakdown between PLG self-serve and enterprise deals
- Churn data by segment (SMB vs. mid-market vs. enterprise)
- AI feature adoption rates and usage-based revenue contribution
- Competitive win/loss rates against Retool and Airtable
- Whether the "GlideOS" rebrand has driven new enterprise pipeline or represents repositioning to chase an already-crowded AI narrative

---

## 11. Founder Interview Questions

1. When you built the original spreadsheet-to-app prototype in 2019, what was the single hardest technical problem to solve, and has that problem changed or resolved with AI assistance?

2. Your $20M Series A was raised in April 2022 -- just before the generative AI wave. How did the AI moment change your roadmap, and what bets did you have to abandon or accelerate?

3. What does your best customer look like in terms of company size, industry, and the specific use case they first built in Glide -- and what is their typical ARR contribution after 12 months?

4. How do you think about the risk that Google (AppSheet) or Microsoft (Power Apps) improve their product's design quality and AI generation to the point where they become credible for the business-user audience you own?

5. The "GlideOS" positioning implies you want to be the operating system for business -- not just an app builder. What does that concretely mean in terms of product roadmap over the next 18 months?

6. What is your net revenue retention across cohorts, and which customer actions are the strongest leading indicators of expansion versus churn?

7. You have 46 people. How is headcount allocated between product/engineering, sales, and customer success, and where are you adding next given current growth rates?

8. The AI generation workflow reduces the time to build an app -- but does it reduce the time for a non-technical user to maintain and iterate on that app once deployed? What is your vision for ongoing app lifecycle management?

9. What percentage of your revenue comes from self-serve PLG versus sales-assisted deals, and how do you think about the threshold at which a customer should be handed to a sales rep?

10. If a large enterprise offered to acquire Glide today at a meaningful but not transformative premium, what would make you say no -- and what would have to be true about Glide's standalone trajectory to justify continuing independently?
