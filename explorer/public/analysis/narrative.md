# Investment Memo: Narrative
**AI Agents for End-to-End Testing (Zorro)**
*YC Winter 2023 | Founded 2023 | San Francisco | 5 employees*

---

## 1. Industry Reality and Underlying Pain

End-to-end (E2E) testing is one of the most universally acknowledged pain points in software development -- and one of the most consistently under-invested areas despite that acknowledgment. The problem is a compounding maintenance trap: writing Playwright, Selenium, or Cypress tests against a web application requires selecting precise DOM elements (CSS selectors, XPath, test IDs), encoding exact timing assumptions, and maintaining those selectors as the UI evolves. In a fast-moving B2B SaaS product with weekly or biweekly deployments, the tests written last month are already brittle. Engineers update UI components, rename elements, change routing, and alter load timing -- each change potentially breaking dozens of existing tests.

The practical result: engineering teams systematically underinvest in E2E test coverage because the return on investment is poor. Writing a test suite takes days; maintaining it takes ongoing engineering time that could be spent building features; and a test that fails 30% of the time due to timing or selector issues (flaky tests) provides worse information than no test at all, because engineers learn to ignore it. Industry surveys consistently show that large fractions of test failures are false positives (test flakiness, not real regressions), and that teams with significant Playwright/Cypress test suites spend more engineering hours debugging failing tests than the bugs those tests would have caught cost to fix. This creates a vicious cycle where test coverage erodes over time, regressions reach production, and engineering leadership periodically reinvests in testing only to find the same problem recurs.

---

## 2. Why This Problem Deserves a Company Now

Two technical developments make 2023-2025 the right time for an AI-native testing solution. First, large multimodal models can now understand web application UI semantically -- not through brittle CSS selectors but through visual understanding of what a button says and what it does. This means tests can be written and maintained in terms of user-visible behavior rather than DOM internals. Second, the concept of self-healing tests -- where the test agent detects that a selector has changed, identifies the new element using visual and semantic signals, and updates its reference automatically -- is now technically feasible. These two capabilities together make it possible to promise what previous test automation tools could not: tests that stay green as the application evolves without manual maintenance.

The B2B SaaS testing market is particularly acute because B2B apps are complex (multi-step workflows, role-based access, API-dependent UI states) but fast-moving (frequent releases driven by customer feedback). This is exactly the environment where E2E test maintenance cost is highest and where Playwright/Cypress suites become unmaintainable fastest.

---

## 3. What Customers Did Before

Before Narrative, engineering teams had three primary options for E2E testing:

1. **Hand-written Playwright / Cypress / Selenium tests**: Maximum control and expressiveness but highest maintenance burden. Required dedicated QA engineers or significant developer time. Flaky tests were managed by retrying, quarantining, or deleting them. Bug reports when tests failed were cryptic stack traces requiring developer interpretation.

2. **Record-and-playback tools (TestCafe, Katalon, Sauce Labs)**: Lower skill barrier to create tests but even more brittle than hand-written tests because selectors were recorded mechanically and broke on any UI change.

3. **Manual QA**: The default for teams that gave up on automated E2E testing -- costly, slow, and does not scale with deployment frequency.

The common outcome: teams with Playwright/Cypress had test suites that covered happy paths but were not maintained for edge cases, and engineers developed learned helplessness about E2E coverage (our tests are always red, we just ship and see what breaks in production).

---

## 4. Product Mechanics

Narrative's product, branded Zorro, works through a record-then-automate flow:

**Test Recording**: Users record user journeys through their web application. Rather than recording CSS selectors or XPath, Zorro captures the semantic intent of each action (click the Submit Order button, fill in the Email field, navigate to the Settings page).

**Self-Healing**: When the application UI changes between test runs, Zorro's agents detect that a selector has changed, identify the corresponding element using visual and semantic understanding, and update the test reference automatically. The test continues to pass through UI changes without manual intervention -- eliminating the primary maintenance burden.

**Flaky Selector and Timing Handling**: The agents handle timing variability (elements that take variable time to load, animations) without requiring explicit waits or retry logic from the test author. This directly addresses the most common source of test flakiness.

**Plain English Bug Reports**: When a test genuinely fails (a real regression rather than a selector issue), Zorro generates a bug report in plain English describing what went wrong, what the expected behavior was, and what was observed -- making triage accessible to non-engineers and accelerating the time-to-fix cycle.

Named customers: Nanonets, Commenda, Drumkit, Metal, and Vega. Notably Nanonets is a fellow YC company, suggesting initial traction through the YC network.

---

## 5. Key Wedge and Differentiation

Narrative's primary differentiation is self-healing plus plain English bug reports -- a combination that addresses both the creation cost (record, do not write code) and the maintenance cost (agent heals selectors) of E2E testing. The plain English bug report is particularly differentiating for B2B SaaS: product managers, customer success, and engineering leads who are not deep in Playwright stack traces can immediately understand what broke, which accelerates triage and reduces the is-this-a-real-bug-or-a-flaky-test debugging overhead.

The positioning as Zorro -- the AI-native replacement for Playwright -- is aggressive and clear. Rather than positioning as a complementary tool, they are explicitly targeting Playwright replacement -- a bold claim that requires the product to match Playwright's expressiveness for complex test scenarios while delivering the maintenance advantage.

---

## 6. Customer Profile

Primary ICP: B2B SaaS engineering teams of 5-50 engineers, deploying weekly or more frequently, who have existing Playwright/Cypress suites that are becoming unmaintainable or who are starting to build E2E coverage for the first time and want to avoid the maintenance trap. The named customer list (Nanonets, Commenda, Drumkit, Metal, Vega) is consistent with early-stage YC-network traction at small-to-mid-size SaaS companies. The 5-person team and single job posting suggest they are still in the early customer development phase, not yet at a scale requiring a structured enterprise sales motion.

---

## 7. Business Model and Pricing

Pricing is not publicly disclosed. Based on the product category and comparable tools:
- Likely a per-seat or per-test-run SaaS model.
- Pilot-first sales motion (explicitly referenced on the website: Start a pilot).
- Enterprise pricing for larger teams with more complex applications.

The Start a Pilot CTA suggests a sales-assisted motion rather than fully self-serve -- appropriate for a product where value realization requires seeing the self-healing capability work on a specific customer's application. Comparable tools: Playwright is free (open source); Cypress is $67/user/month for team; Mabl (AI-assisted testing) is enterprise-priced at $1,500+/month. Narrative's pricing likely sits between Cypress and Mabl given their positioning.

---

## 8. Competitive Landscape

- **Playwright (Microsoft) / Selenium / Cypress**: The incumbents Narrative is positioning to replace. Free or low-cost but require engineering skill to write and maintain. The switching cost is inertia and existing test suite investment, not price.
- **Mabl**: AI-assisted E2E testing with self-healing capabilities; been in market since 2017; targets mid-market to enterprise. Most direct comparable to Narrative's positioning.
- **Testim**: AI-powered test automation with self-healing; acquired by Tricentis. Similar self-healing pitch but older architecture.
- **Applitools**: Visual AI testing with self-healing for visual regressions; more focused on visual than functional testing.
- **QA Wolf**: Managed QA service that writes and maintains Playwright tests -- a services-wrapper approach rather than software; directly competitive with Narrative's promise of low-maintenance E2E coverage.
- **Octomind**: AI-native E2E testing tool with similar self-healing pitch; German startup, direct competitor.
- **BrowserBase / Steel**: Browser infrastructure for AI agents; infrastructure layer that Narrative could potentially build on.

The most formidable near-term competitor is QA Wolf, which solves the same customer pain (Playwright maintenance burden) through a managed service rather than software -- they absorb the maintenance cost by having humans fix broken tests rather than AI self-healing them.

---

## 9. Expansion Path

Near-term expansion: deeper B2B SaaS focus with integrations into CI/CD pipelines (GitHub Actions, CircleCI, Jenkins), JIRA/Linear for bug report routing, and Slack/Teams for test failure notifications. Medium-term: expand beyond web browser testing to mobile web, API contract testing, and accessibility testing -- all addressable with a similar agent-based approach. Longer-term: position as the general-purpose QA intelligence layer for software teams -- ingesting test results, production error logs, and user session recordings to proactively identify regression risk before tests are even written. The data flywheel: every test run on Narrative trains better self-healing models, creating a compounding advantage as the installed base grows.

---

## 10. What Is Missing from Public Data

- Revenue and number of paying customers are not disclosed; the customer list of 5 named companies is small for a W23 company, suggesting either recent pivot or slow early traction.
- The product was described in the YC launch materials as end-to-end tests but the current website prominently features Zorro branding and AI-native replacement for Playwright -- there appears to have been a rebrand or significant pivot in product positioning since the original launch. The nature and timing of this change is not explained publicly.
- The founder's background (Uber Freight, Crew, Thumbtack, Palantir, Ridecell) is strong on operations and marketplace products but does not include QA tooling or testing-specific experience -- worth exploring the origin of the technical insight.
- No disclosed funding beyond YC standard deal; for a W23 company (now 2+ years post-YC), the absence of a disclosed seed round is a potential signal worth exploring.
- The self-healing mechanism's technical implementation is not described -- specifically, whether healing is ML-model-based, heuristic, or LLM-prompted, and what the false-positive rate is when a genuine regression is misidentified as a selector change.

---

## 11. Founder Interview Questions

1. What is the current ARR and month-over-month growth rate, and how many active paying customers does Narrative have today beyond the 5 named on the website?
2. The product appears to have rebranded to Zorro and shifted positioning from AI agents for E2E testing to AI-native replacement for Playwright -- what drove this change, and what did you learn from earlier positioning that led to the current one?
3. QA Wolf solves the same customer problem (Playwright maintenance burden) through a managed service rather than software -- how do you win against them in a competitive evaluation, and what is your win rate in head-to-head deals?
4. The self-healing mechanism is the core technical differentiator -- how does it work under the hood, and what is the false-positive rate (real regression incorrectly healed as a selector change, masking an actual bug)?
5. For a W23 company now 2+ years post-YC, what is the current funding situation -- have you raised beyond the YC deal, and if not, what has prevented a seed round close?
6. Your named customers include Nanonets (a YC portfolio company) -- what proportion of your current customer base came through the YC network versus organic or outbound, and what does the conversion rate look like for non-YC-network prospects?
7. B2B SaaS apps often have authenticated flows, multi-step onboarding, role-based access, and complex state -- can you walk through how Zorro handles a test scenario involving an authenticated session, file upload, and API-dependent UI state update, and where the self-healing model struggles?
8. What is the average time a new customer takes to go from recording first user journey to first test run in CI/CD, and what are the most common failure points in that onboarding path?
9. Mabl and Testim have been in the AI-assisted testing market for several years -- what specifically does Narrative do better than Mabl for a B2B SaaS customer, and can you point to a customer who switched from Mabl?
10. The plain-English bug report feature sounds valuable for non-engineers -- are product managers or customer success teams actually using Narrative's bug reports directly, or is the real buyer always an engineering lead, and how does that shape your product roadmap?
