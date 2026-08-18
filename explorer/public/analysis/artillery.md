# Artillery — VC Analyst Investment Memo

**YC Batch:** S21 | **Location:** Limerick, Ireland | **Category:** Developer Tools / DevOps / Testing Infrastructure
**Team:** 5 | **Founded:** 2021 | **Website:** artillery.io
**Data Confidence:** Medium — detailed product website, open-source GitHub presence, named enterprise case studies (Okta, Evervault, Heroic Labs), no disclosed revenue or funding beyond YC batch

---

## Industry Reality and Underlying Pain

Engineering teams ship broken software to production every day, not because they are careless, but because the tools for validating performance and reliability before deployment are either too complex to use routinely, too siloed to cover the full production failure surface, or too disconnected from modern development workflows to be integrated into CI/CD pipelines without significant custom work. The consequences are real: a load spike during a product launch that crashes the system, an E2E test suite that passes in development but fails in production due to environment differences, a critical user journey that worked fine last week but silently broke after a deployment.

The testing and observability landscape has fragmented significantly over the past decade. Dedicated load testing tools (Gatling, k6, JMeter) require significant configuration expertise and are typically operated by specialists, not the developers writing the code. Playwright and Cypress have made end-to-end browser testing accessible, but running those tests at scale — hundreds of concurrent browser sessions simulating real user traffic — is a cloud infrastructure problem that most teams do not want to solve themselves. Synthetic monitoring (detecting production issues by regularly running scripted user journeys against the live system) is offered by tools like Datadog Synthetics and Pingdom but is typically disconnected from the load testing and E2E testing workflows that the same team uses. The result is that teams maintain three separate tool chains with three separate configurations, three separate reporting dashboards, and three separate budget line items — a 5-8 tool stack as Artillery's description specifically states.

The developer productivity argument is also significant. Modern engineering teams are expected to own production reliability (the SRE model), ship faster (CI/CD pipelines, trunk-based development), and maintain quality across increasingly complex microservice architectures. Achieving all three simultaneously requires testing infrastructure that is fast to set up, easy to maintain, and integrated into the deployment pipeline. Tools that require days to configure and specialists to operate create a bottleneck that slows the entire delivery process.

## Why This Problem Deserves a Company Now

The immediate timing trigger is the mainstreaming of Playwright for E2E testing. Playwright has emerged as the dominant E2E testing framework for web applications, replacing Selenium and competing effectively with Cypress. But running Playwright tests at scale — across many parallel browser instances — requires cloud infrastructure that is not part of the Playwright project itself. Artillery has built a "Scalable Playwright E2E testing" product that runs Playwright tests at scale, which is a clear demand signal: teams that have already invested in Playwright need a way to run it at volume without building their own cloud infrastructure.

The AI-assisted development wave is also a tailwind. Artillery mentions being "built to work with coding agents" — as AI code generation becomes more prevalent, the volume of code being shipped increases and the need for automated quality validation (which humans cannot perform at AI coding speeds) becomes more acute. The website explicitly offers a feature allowing an AI to analyze whether Artillery is a good fit for a team, signaling product positioning aligned with the AI-native development workflow.

## What Customers Did Before

The fragmented prior state involved teams typically using k6 or JMeter for load testing, Playwright or Cypress for E2E tests (run locally or in basic CI with limited parallelism), and Datadog Synthetics or Pingdom for production monitoring — three separate tools, three separate billing relationships, three separate learning curves. Enterprise teams with dedicated SRE or platform engineering functions could invest in building and maintaining this stack, but smaller teams or teams without dedicated SRE resources were forced to either accept the complexity or skip testing categories entirely.

The case studies on Artillery website illustrate the prior state: Heroic Labs used Artillery and AWS to load test to two million concurrent players — a test that would have required either a significant in-house engineering investment to build or a specialized professional services engagement with a legacy load testing vendor (LoadRunner, for example) at significant cost. Okta uses Artillery to ensure high availability and low latency for fine-grained authorization — again, a use case where the alternative was either a bespoke internal solution or an expensive enterprise testing vendor.

## Product Mechanics

Artillery is a unified platform covering three testing and monitoring categories. First, load testing: Artillery can generate high-volume HTTP, WebSocket, and other protocol traffic against APIs and services, simulating thousands to millions of concurrent users to identify performance bottlenecks before they manifest in production. Second, scalable Playwright E2E testing: Artillery runs Playwright browser-based end-to-end tests at scale, parallelizing test execution across many cloud instances without requiring teams to manage the cloud infrastructure themselves. A "Turbo runner" feature (described as beta) appears to accelerate test execution speed further. Third, synthetic monitoring: Artillery can run continuous checks against production systems — scripted user journeys or API health checks — at configurable intervals, providing early warning of production degradations before they reach customer-visible severity.

The unification of these three capabilities under a single platform, single test definition format, and single reporting and collaboration interface is the core product value: write your tests once, use them for load testing during development, E2E testing in CI/CD, and continuous monitoring in production. The open-source foundation (the Artillery project on GitHub is well-established in the developer community) provides free adoption that converts to paid cloud usage as teams need scale.

The website notes integration with coding agents, suggesting the product generates or interprets tests in formats compatible with AI-assisted code generation workflows — a positioning move to capture the growing cohort of teams using GitHub Copilot, Claude, and similar tools as primary development partners.

## Key Wedge and Differentiation

Artillery primary differentiation is the unified platform — combining load testing, E2E testing, and synthetic monitoring in a single tool rather than requiring three separate products. This integration reduces cognitive overhead, eliminates configuration divergence between the test types, and allows test scripts written for one purpose (E2E test) to be reused for another (load test or synthetic check) with minimal modification.

The Playwright-native load testing capability is the most defensible wedge at this moment: Playwright is the ascendant E2E framework, and teams that have invested in Playwright test suites represent a natural demand pool for Artillery cloud execution. The open-source core creates developer familiarity and trust that accelerates enterprise adoption — developers who have used the Artillery open-source project recommend it to their organizations rather than a product they encounter for the first time in a procurement evaluation.

The single-founder company (Hassy Veldstra, described as an SRE and open-source developer turned founder) with a team of 5 after several years of operation raises questions about the growth trajectory, but the sustainability of a founder-driven open-source developer tools business is well-established in the infrastructure category (HashiCorp, Grafana, Airbyte).

## Customer Profile

The primary buyer is a platform engineering lead, head of infrastructure, or SRE manager at a software-intensive company — companies where reliability under load is a business-critical property (gaming, fintech, enterprise SaaS, e-commerce). The evaluation is driven by developers who discover Artillery through the open-source project and advocate for adoption. Enterprise procurement involves assessment of compliance (SOC 2), SLA, support quality, and total cost of ownership versus DIY alternatives. Named enterprise customers (Okta, Evervault, Heroic Labs/Code Wizards) demonstrate that the product operates at meaningful scale in production environments.

## Business Model and Pricing

Artillery open-source project is free. The paid product is almost certainly cloud-hosted test execution (inferred) — teams run large-scale load tests or parallel Playwright tests by using Artillery cloud infrastructure rather than provisioning their own AWS or GCP instances. Pricing is likely based on virtual user minutes or browser instance hours for load testing, and test execution minutes for Playwright E2E runs, with monthly volume tiers or enterprise flat-rate contracts (inferred). The synthetic monitoring product likely has a check frequency and check count-based pricing model. No specific pricing is publicly disclosed on the website beyond what is implied by the product structure.

## Competitive Landscape

Load testing competitors include k6 (now Grafana k6, open-source with cloud offering), Gatling (Java-based, enterprise focus), JMeter (legacy, complex), and BlazeMeter (CA/Broadcom acquisition). In the Playwright-specific space, Playwright Testing from Microsoft (Azure-based) is a credible direct competitor for the E2E execution scaling use case. Synthetic monitoring competitors include Datadog Synthetics, New Relic Synthetics, Pingdom, and Checkly (a startup specifically focused on developer-friendly synthetic monitoring). Artillery unique position is the combination of all three in a single platform, but the risk is that each individual category is dominated by a well-funded specialist (Grafana k6 in load testing, Datadog in monitoring) that can match Artillery capabilities within a platform where the customer is already paying.

## Expansion Path

The natural expansion is enterprise depth: compliance certifications, private cloud deployment options, more sophisticated reporting and collaboration features for multi-team organizations, and API integrations with CI/CD platforms (GitHub Actions, GitLab CI, CircleCI). AI-assisted test generation — using LLMs to automatically generate test scripts from OpenAPI specs, recorded user sessions, or natural language descriptions — is the highest-leverage product expansion that could differentiate Artillery significantly from competitors who have not invested in AI-native test authoring. The coding agent integration mentioned on the website suggests this direction is already being explored.

## What Is Missing from Public Data

Revenue, ARR, and customer count are not publicly disclosed. The funding status beyond the YC batch investment is unknown — no follow-on funding has been announced publicly, which for an S21 company is notable. The team size of 5 and single founder structure raises questions about whether the company has found a sustainable business model or is operating as a bootstrapped developer tools business rather than a venture-scale company. The specific pricing tiers, enterprise contract values, and churn rates are all unknown.

## Founder Interview Questions

1. Artillery has been operating since S21 — what is your current ARR, how has it grown over the past year, and have you raised any capital beyond the YC batch investment?
2. The team size of 5 after several years of operation is small for a VC-backed company — is Artillery a venture-scale business, a profitable bootstrapped company, or something in the middle, and how are you thinking about the growth trajectory?
3. The Playwright-native load testing capability seems like your most differentiated wedge right now — how much of your new customer acquisition is driven by teams that are already invested in Playwright versus teams adopting Playwright and Artillery together?
4. k6 (now part of Grafana) is a well-funded competitor with a similar developer-first, open-source, cloud-hosting model — what is your specific differentiation when a prospect compares Artillery and k6 side by side?
5. Microsoft offers Playwright Testing as an Azure service — how do you position Artillery against a product from the same team that created Playwright, offered through the cloud provider where many teams are already paying?
6. The open-source Artillery project gives you developer mindshare but may limit your pricing power (users can always self-host) — what is your conversion rate from open-source to paid, and at what scale do teams typically convert?
7. You mention being "built to work with coding agents" — what does that mean specifically in the product today, and is there a roadmap for AI-generated test scripts from API specs or user journey descriptions?
8. Datadog and New Relic both offer synthetic monitoring integrated with their broader observability platforms — what is your competitive response when an existing Datadog customer says they will just use Datadog Synthetics?
9. At 5 people, what is the team composition (engineering, sales, marketing, support), and where is the leverage — are you growing primarily through developer word-of-mouth and self-serve, or do you have enterprise sales motion?
10. What does "productionizing" look like for Artillery customers — what are the most common expansion patterns (a team that starts with load testing adds synthetic monitoring, or a team that starts with E2E adds load testing), and what is your average ACV?
