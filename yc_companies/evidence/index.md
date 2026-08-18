# Evidence - Business Intelligence as Code

**URL:** https://www.evidence.dev
**Description:** Evidence is an open source, code-based alternative to drag-and-drop BI tools. Build polished data products with just SQL and markdown.

---

## Business intelligence
for teams and agents

### Everything as code

Define your entire BI platform as code in a repo.
Build, automate, and ship analytics with our editor or any coding agent.

Analytics agent
Build your analytics agent with custom context and skills.
Reports and dashboards
Author pages with Markdown, SQL, and components.
Access
Manage page-level access control in a single version-controlled file.
Theme
Dozens of theme tokens to ensure your project matches your brand.

agent
context
skills
evals
pages
growth.md
retention.md
changelog.md
finance
board
customers
evidence.config.yaml
access.yaml
theme.yaml
pages
/
growth.md

Reports and dashboards. Defined as Markdown files with SQL and components.

1
# Growth
2
3
Signups and weekly active teams.
4
5
{% big_value data="fct_activity" value="count(distinct team_id)" /%}
6
{% big_value data="fct_signups" value="count(*)" /%}
7
8
{% bar_chart
9
data="fct_activity"
10
x="date"
11
y="count(distinct team_id)"
12
date_grain="week"
13
/%}
feat/growth-dashboard
snowflake
analytics — claude

Cloud editor

Evidence Studio includes a complete development environment for your Evidence project. Nothing to install or configure.

CLI

Run a local preview while you work, validate your Evidence markup, and give your agent every tool it needs to be productive.

Copy instructions for your agent

Ship like software

Deep Git integration with everything you need to collaborate with coding agents.

Push to deploy
Merge your changes and instantly ship them to your users.
Instant rollback
Roll back or revert a change the moment you need to.
Branch previews
See each branch live before it reaches production.
Continuous integration
Automated checks run on every pull request.

#### Ship like software

Deep Git integration with everything you need to collaborate with coding agents.

Push to deploy
Merge your changes and instantly ship them to your users.
Instant rollback
Roll back or revert a change the moment you need to.
Branch previews
See each branch live before it reaches production.
Continuous integration
Automated checks run on every pull request.

### Analytics agent

Give everyone on your team an agent that answers questions and builds reports. Extend the agent with custom context and skills managed in your repo.

Search
Chat
Insights

Growth

Growth
Open Trials
PLG Onboarding
Active Deals
Lost Deals

Cloud Costs

Daily spend

Product

Feature Launches
Adoption
Changelog

How did weekly active teams trend last quarter?

Thought for 9 seconds

Weekly active teams grew 34% last quarter, from 1,113 to 1,492 — most of the gain landed after the April release.

Ask anything about your data…

New
Recent
Weekly active teams
Save

Understands your project
Every dashboard and report is leveraged as context by the agent.
Builds new insights
Enable your team to create and save their own analysis.
Works everywhere
Available in Slack or any MCP client, including Claude Desktop and ChatGPT.
Custom context
Provide the agent with custom context and instructions to better understand your business.
Skills
Build analytical playbooks including visualizations, inputs, and clarifying questions.
Evals and observability
Track performance, inspect failures, and build a continuous feedback loop.

### Dashboards, reports, apps, and everything in between

Build polished analytical experiences for any use case.

### Analytics for your customers

Everything you need to deliver compelling embedded or white-labeled analytics products.

Payment Utilization
Jul 1, 2025 – Jun 30, 2026
All
Card
ACH
Wallet
Volume
$2.41M
+12.4%
Net revenue
$48.2k
+8.1%
Auth rate
98.2%
+0.4pt
Customers
1,284
+6.2%

Payment volume

$300k
$200k
$100k
Jul
Sep
Nov
Jan
Mar
May

Volume by method

Card
70%
$1.70M
ACH
22%
$520k
Wallet
8%
$190k

Top customers

Customer	Method	Volume	Share
Vandelay Industries	Card	$412k	17.1%
Kruger Industrial	ACH	$386k	16.0%
Pendant Publishing	Card	$344k	14.3%
Sandalwood Group	Card	$298k	12.4%
Royal Bakery	Wallet	$231k	9.6%
Peterman Catalog	Card	$174k	7.2%
Monk’s Café	Card	$147k	6.1%
Whatley Dental	ACH	$121k	5.0%
Del Boca Vista	Wallet	$101k	4.2%
Poppie’s Pizzeria	Card	$82k	3.4%
Tyler Chicken	ACH	$65k	2.7%
Atomic Sub	Wallet	$48k	2.0%

Embedded

Embed reports and dashboards directly in your product with our API.

White labeled

Give your customers direct access to a white-labeled version of Evidence with your brand.

Themes
Dozens of theme tokens to ensure your project matches your brand.
Multi-tenancy
Manage customers, workspaces, and permissions at scale.
Page-level access control
Control exactly which pages every user and tenant can see.
Performance at scale
Deliver fast experiences across large customer deployments.

#### Payment Utilization

Jul 1, 2025 – Jun 30, 2026
All
Card
ACH
Wallet

Volume
$2.41M
+12.4%
Net revenue
$48.2k
+8.1%
Auth rate
98.2%
+0.4pt
Customers
1,284
+6.2%

Payment volume

$300k
$200k
$100k
Jul
Sep
Nov
Jan
Mar
May

Volume by method

Card
70%
$1.70M
ACH
22%
$520k
Wallet
8%
$190k

Top customers

Customer	Method	Volume	Share
Vandelay Industries	Card	$412k	17.1%
Kruger Industrial	ACH	$386k	16.0%
Pendant Publishing	Card	$344k	14.3%
Sandalwood Group	Card	$298k	12.4%
Royal Bakery	Wallet	$231k	9.6%
Peterman Catalog	Card	$174k	7.2%
Monk’s Café	Card	$147k	6.1%
Whatley Dental	ACH	$121k	5.0%
Del Boca Vista	Wallet	$101k	4.2%
Poppie’s Pizzeria	Card	$82k	3.4%
Tyler Chicken	ACH	$65k	2.7%
Atomic Sub	Wallet	$48k	2.0%

### Enterprise

Seamlessly integrate with your existing identity and security infrastructure.

### Open source foundations

Evidence Core is open source and shaped by thousands of analysts, developers, and enthusiasts.

---
## Images

![Apple](images/01_apple_logo.svg)
![DC Government](images/02_dc_gov_logo.svg)
![Dialogue](images/03_dialogue_logo.png)
![Modern Animal](images/04_modern_animal_logo2.png)
![Dude Perfect](images/06_logo-dude-perfect-text.svg)
![Clemson University](images/07_clemson_logo.png)
![Philadelphia](images/08_philly_logo.png)
