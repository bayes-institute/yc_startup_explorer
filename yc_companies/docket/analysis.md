# Investment Memo: Docket

**Batch:** P25 (Spring 2025)
**Category:** AI / Developer Tools / B2B / Enterprise Software
**Stage:** Early-stage (Seed)
**Analyst Date:** 2026-08-10

---

## 1. Executive Summary

Docket is an AI-driven QA testing platform that lets engineering and product teams write end-to-end tests in plain English and keeps those tests current automatically -- powered by vision-first execution that uses actual screen coordinates rather than brittle CSS selectors. Founded by engineers from Stripe, Brex, Citadel, and Patreon, Docket solves a pervasive and expensive pain point in software development: the perpetual cycle of writing, breaking, and maintaining automated tests. With named enterprise customers including eXp Realty ($4.8B public company) and Centerpoint Connect, a documented CI/CD integration workflow, and cross-platform coverage (web, iOS, Android), Docket has established early evidence that its vision-first approach is meaningfully differentiated. This is a credible seed-stage developer tools bet with a clear architectural wedge, strong founder credentials, and growing enterprise validation.

---

## 2. Problem and Market Opportunity

Automated software testing is one of the most universally painful developer workflows. Traditional test automation frameworks (Selenium, Cypress, Playwright) rely on DOM selectors and CSS paths that break every time the UI changes. A button that moves, a selector that gets renamed, or a new banner appearing in the layout can invalidate an entire test suite overnight. The result: engineering teams either invest enormous time maintaining brittle automation or rely on slow, expensive manual QA -- neither of which scales with modern development velocity.

The global QA testing market is estimated at $45B+ and growing. The shift to AI-native development workflows (AI-generated code increases test surface area) and faster release cadences (weekly to daily deploys) amplify the urgency of scalable, low-maintenance test automation. Key verticals with acute pain include SaaS platforms, real estate tech, healthcare software, and any business running complex multi-step user flows.

---

## 3. Product and Technology

Docket's core architectural differentiation is vision-first test execution:

- **Coordinate-Based Navigation:** Instead of targeting HTML selectors, Docket captures the exact (x,y) screen coordinates where a user would click -- making tests structurally immune to selector changes, class renames, and most DOM restructuring.
- **Self-Healing Tests:** When UI elements move (a button shifts, a menu reorganizes, a new banner appears), Docket automatically updates click locations without human intervention. This addresses the number one reason test suites fail to scale.
- **Plain English Test Authoring:** Tests are written in natural language describing what to do, not how to do it programmatically -- democratizing authoring beyond QA engineers to PMs, customer success reps, and trainers.
- **AI Steps for Dynamic Flows:** For unpredictable UI states, Docket's AI handles navigation in real time with adaptive, human-like coverage and no scripting required.
- **Cross-Platform:** Covers web, iOS, and Android from a single platform and framework.
- **CI/CD Integration:** Native GitHub Actions integration with gated deployment workflow -- Docket runs the test suite, posts pass/fail status to the commit, and gates or manual-overrides the deployment accordingly.
- **URL Overrides:** Supports testing against preview environments (e.g., Vercel preview deployments) with per-suite and per-test URL overrides -- critical for modern CI workflows.

The technical approach is meaningfully different from incumbent tools. The self-healing benefit alone justifies the architecture for many enterprise use cases.

---

## 4. Business Model

Docket offers a freemium entry point ("Get Started for Free") alongside a paid enterprise tier (demo-required). The standard PLG model for developer tools. The most likely monetization structure:

- **Free tier:** Limited test runs or suite size, sufficient for individuals and small teams to evaluate.
- **Paid tiers:** Per-seat or per-run volume pricing, with enterprise contracts for large organizations.
- **CI/CD usage expansion:** As tests run on every deploy, usage scales with customer engineering velocity -- natural expansion revenue without explicit upsell friction.

---

## 5. Traction and Customer Validation

Docket has two detailed public case studies that provide concrete evidence of product-market fit:

**eXp Realty (NASDAQ: EXPI, $4.8B market cap platform)**
- 100+ team members with Docket accounts across multiple teams and subsidiaries
- Acceptance criteria validation reduced from hours per sprint to minutes
- Organic adoption expansion from initial pilot to company-wide usage
- Zoocasa team (eXp subsidiary) integrating Docket into their CI/CD pipeline
- Quote: "The ease of use and the self-healing are the big ones for us. People write a test once, and it keeps working even when the UI changes."

**Centerpoint Connect (commercial roofing SaaS, hundreds of North American customers)**
- Full regression coverage across 5 modules in under 30 minutes (previously hours)
- 85% faster releases
- Tests authored by non-technical team members including PMs, customer service, and trainers
- Competitive displacement of Selenium -- a meaningful win
- Quote: "Before Docket, regression testing required hours of constant upkeep. Now we run the full suite in under 30 minutes."

**Nest Genomics:** Multi-step clinical forms with branching logic handled visually with no selectors to maintain.

Three named enterprise customers with quantified outcomes and organic expansion behavior is strong early validation for a developer tools company.

---

## 6. Competitive Landscape

| Tool | Approach | Key Weakness vs. Docket |
|---|---|---|
| Selenium / WebDriver | Selector-based, code-heavy | Brittle; requires engineering bandwidth to maintain |
| Cypress | JS-based, selector-dependent | Limited cross-browser and mobile; developer-only authoring |
| Playwright | Microsoft-backed, selector-based | Same fragility; no self-healing |
| Testim / Mabl / Functionize | AI-augmented selector-based tools | Selector dependency remains; less differentiated |
| Rainforest QA | NL test authoring, human-crowdsourced | Slow; not automated; not CI-native |
| Applitools | Visual testing with AI | Screenshot comparison only, not full workflow execution |

Docket's clearest differentiation is the combination of: (a) coordinate-based execution that eliminates selector brittleness entirely, (b) self-healing that is automatic rather than requiring reauthoring, and (c) non-technical authoring that expands the test-writer population beyond engineers. No existing tool has published a comparable architecture. The risk is that Cypress or Playwright adopts a similar approach -- but the coordinate-based paradigm requires a meaningfully different architecture, not just a feature addition.

---

## 7. Team Assessment

**Nishant Hooda (Co-Founder)**
- Software engineer at Stripe (payments infrastructure, extremely high engineering bar)
- Software engineer at Brex (fintech with demanding QA and compliance requirements)
- Direct exposure to the pain of test maintenance at scale in production-critical environments

**Boris Skurikhin (Co-Founder)**
- Quantitative developer at Citadel (one of the world's most demanding technical environments)
- Software engineer at Patreon (consumer platform with complex UI and high release cadence)
- Active on Twitter/X; the GitHub Actions integration and CI documentation suggest strong execution on developer experience

The founding pair has unusually relevant experience -- they have lived the QA problem from both financial engineering and consumer software perspectives. Citadel's quant trading systems require near-zero fault tolerance; Stripe's payment infrastructure runs with some of the most rigorous testing practices in the industry. These are not founders guessing at the pain. YC group partner Aaron Epstein is experienced in B2B SaaS and developer tools.

---

## 8. Go-to-Market Strategy

Docket's go-to-market strategy follows the classic developer tools playbook:

- **Bottom-up / Product-Led Growth:** Free tier enables individual engineers and QA leads to evaluate and adopt without procurement involvement. Usage expands organically within engineering organizations.
- **CI/CD as a Viral Loop:** Once integrated into a CI pipeline, Docket runs on every deploy -- it becomes infrastructure, not a discretionary tool. This creates natural lock-in and makes removal disruptive.
- **Enterprise Expansion:** The eXp Realty pattern (pilot to company-wide rollout to subsidiary adoption) illustrates the land-and-expand motion.
- **Non-Technical Authoring as a Wedge:** By enabling PMs and customer success teams to write tests, Docket creates internal advocates beyond engineering -- a powerful enterprise adoption accelerant.

---

## 9. Key Risks and Mitigations

| Risk | Severity | Mitigation |
|---|---|---|
| Cypress/Playwright adding self-healing natively | High | Coordinate-based architecture is harder to retrofit than a feature add |
| Speed and cost of visual rendering vs. headless DOM testing | Medium | Enterprise customers accept the tradeoff for reliability |
| Two-person team with limited sales capacity | Medium | PLG motion minimizes need for large sales team at early stage |
| Enterprise sales cycle length | Medium | Free tier plus CI integration reduces time-to-value |
| Reliability of AI navigation on complex dynamic UIs | Medium | Hybrid approach (coordinates plus AI steps); human override on CI failure |
| Platform risk from AI coding tools generating their own tests | Low-Medium | Different workflow: AI coding assistants don't solve UI test maintenance |

---

## 10. Investment Thesis

Docket has found a genuine architectural insight -- coordinate-based, vision-first test execution -- that solves the most persistent failure mode in test automation (selector brittleness) without requiring a complete re-architecture of how teams think about testing. The self-healing capability alone is a compelling value proposition for any engineering organization that has burned time on Selenium maintenance. The founding team's direct experience of this pain at Stripe, Brex, Citadel, and Patreon gives them unusually credible product intuition. Early enterprise traction with a public company ($4.8B market cap) and quantified outcomes (85% faster releases, hours to 30 minutes) demonstrates that the product works in production environments. The CI/CD integration creates infrastructure-level lock-in. At the right valuation, this is a strong seed-stage developer tools investment with a clear path to becoming a category-defining QA platform.

---

## 11. Recommendation

**Strong Conviction -- Proceed to Full Diligence**

Docket combines the right ingredients for a developer tools winner: genuine architectural differentiation, founding team credibility from top-tier engineering environments, concrete enterprise traction with quantified outcomes, and a go-to-market motion that leverages CI infrastructure lock-in. Key diligence priorities: current ARR and growth rate, expansion revenue within existing accounts, technical deep-dive on coordinate-based architecture performance characteristics (speed, reliability, cost per test run), and evaluation of the competitive response risk from Playwright and Cypress maintainers.

---

## 10 Questions for the Founders

1. What is your current ARR, number of paying customers, and month-over-month growth rate? How much is enterprise vs. self-serve?
2. The coordinate-based approach is compelling for UI test reliability, but how does it handle performance? What is the average test execution time vs. a comparable Cypress or Playwright suite?
3. How does Docket handle application state management (login sessions, test data setup, database cleanup) -- areas where Selenium-era tools have established patterns?
4. eXp Realty has 100+ users. What is the ACV of that contract, and what does the renewal and expansion conversation look like?
5. What is your self-healing false-positive rate? If Docket adjusts a click location incorrectly, does it fail loudly or silently pass?
6. Cypress and Playwright have large open-source communities. How do you compete for developer mindshare against tools that are free and deeply embedded in existing workflows?
7. What is the cost structure per test run -- what does cloud rendering cost you, and what does gross margin look like at your current scale?
8. You support web, iOS, and Android. Are all three equally mature, or is one the clear wedge that the others are catching up to?
9. What is the distribution of your customer base by industry? Where are you seeing the fastest adoption?
10. Boris's contact email (boris@docketqa.com) appears in CI/CD support docs -- is support currently founder-led? When do you hire your first dedicated customer success or support role?
