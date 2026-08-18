# Momentic - Investment Memo

**Batch:** W24 | **Location:** San Francisco, CA | **Team:** 15 | **YC Partner:** Harj Taggar
**Tagline:** The agentic quality platform for web and mobile
**Website:** momentic.ai
**Funding:** $3.7M (Mar 2025) + $15M (Nov 2025) = ~$18.7M raised

---

## 1. Industry Reality and Underlying Pain

Software testing is the most consistently underprioritized discipline in product engineering. Every engineering team knows it needs end-to-end (E2E) tests; virtually none has adequate coverage. The reason is structural: traditional E2E testing frameworks -- Selenium, Playwright, Cypress -- require engineers to write and maintain brittle selector-based scripts. A single UI redesign can invalidate hundreds of tests. Maintaining a large E2E test suite at a fast-moving company consumes as much engineering time as writing the features being tested. The result is a predictable equilibrium: teams either maintain a small set of smoke tests for the most critical flows, or abandon automated E2E testing entirely and rely on manual QA, which is slow, expensive, and does not scale with release velocity.

The problem worsens as AI coding assistants accelerate feature output. When tools like Copilot and Cursor enable developers to ship code 2-3x faster, testing coverage gaps widen proportionally -- the feature surface grows faster than the human QA capacity to test it. Companies that adopted aggressive AI coding workflows in 2024-2025 are now discovering their regression rate is climbing even as feature velocity increases.

## 2. Why This Problem Deserves a Company Now

The timing case rests on two intersecting trends. First, LLM-powered vision and reasoning capabilities have crossed the threshold where an AI agent can understand a web or mobile UI, interpret natural language test instructions, and reliably execute them against a live application without requiring selector-based scripts that break on every UI change. This was not reliably achievable before GPT-4V and subsequent multimodal models. Second, the acceleration of AI-assisted software development has created acute demand for testing infrastructure that can keep pace with higher output velocity. The QA bottleneck, already strained, is now critical.

The $15M Series A in November 2025, at 18 months post-YC batch, confirms institutional investor conviction that this is the right moment for this category.

## 3. What Customers Did Before

Engineering teams had five options before Momentic. They wrote Playwright or Cypress scripts manually, accepting the maintenance burden and brittle selector dependencies. They hired dedicated QA engineers or outsourced to offshore QA shops, which is expensive and slow. They used record-and-playback tools like Mabl or TestIM, which reduced scripting burden but still produced fragile selector-dependent tests. They bought enterprise testing platforms like Sauce Labs or BrowserStack for cross-browser execution but still needed to write the underlying tests. Or they deprioritized E2E testing and relied on unit tests plus manual spot-checking -- the most common choice, leaving entire user flows untested.
## 4. Product Mechanics

Momentic allows engineers to write E2E tests in plain English. An instruction like 'log in with test credentials, navigate to the dashboard, create a new report, verify it appears in the list' is parsed by an AI agent that understands the application's UI semantically rather than via CSS selectors or XPath. Tests run in CI pipelines on each commit. When a test fails, an AI agent performs triage -- analyzing screenshots, DOM state, and error logs -- to distinguish genuine regressions from flaky tests or known UI changes, dramatically reducing the false-positive noise that causes teams to distrust and eventually disable automated tests. Coverage maintenance is also AI-assisted: the system can suggest missing test cases based on existing flows.

The platform spans web and mobile, which is technically significant. Mobile testing has historically required separate tooling (Appium, Espresso, XCTest) with even higher maintenance costs, meaning most companies have near-zero automated E2E coverage on mobile. Momentic's unified platform that handles both in plain English addresses a coverage gap that existing solutions treat as two separate product categories.

## 5. Key Wedge and Differentiation

The core differentiator is semantic test execution. Traditional tools fail when a button's class name changes; Momentic's agent understands that 'the Submit button' means the prominent call-to-action in the form, regardless of its underlying selector. This makes tests dramatically more durable and reduces the maintenance burden that has historically killed testing programs. The AI triage capability addresses the other major failure mode -- flaky tests that cry wolf -- by filtering signal from noise intelligently.

With 100+ engineering teams including Notion, Bilt, Quora, Xero, and Webflow as publicly referenced customers, Momentic has validated the product across different tech stacks, team sizes, and application types. The $15M raise from credible institutional investors at 18 months post-YC batch suggests strong revenue traction and retention metrics.

## 6. Customer Profile

Primary buyers are engineering managers, VPs of Engineering, or developer productivity leads at product-focused software companies. The economic buyer is the VP Engineering or CTO. Momentic's customer list -- Notion, Bilt, Xero, Webflow -- clusters around consumer-facing SaaS products with high release velocity and significant mobile surface area. These are teams where QA is a genuine constraint on shipping speed and where a regression escaping to production causes visible user damage. Companies with 20-200 engineers are the sweet spot: large enough to have a real testing problem and budget authority, small enough that a lightweight, self-serve-friendly tool is preferred over a heavyweight enterprise QA platform.

## 7. Business Model and Pricing

No public pricing is available (gated behind Try for Free and Contact Sales). The likely model is per-test-run or per-seat pricing, with enterprise plans covering unlimited runs, priority support, and SSO. Given the 100+ team customer count and the $15M A round, the company likely has meaningful ARR. A ballpark assumption for a company at this stage with a 15-person team and institutional backing is $3-8M ARR, though this is speculative. The usage-based element (AI test runs) creates natural expansion revenue as customers increase test coverage over time.

## 8. Competitive Landscape

The agentic testing space has attracted several players. Meticulous, Reflect, and Octomind are building in a similar direction. Playwright's co-creator launched a competing company. Established players like Sauce Labs and BrowserStack are building AI layers onto existing infrastructure. Microsoft is investing in AI testing capabilities within GitHub Actions and Azure DevOps. The competitive risk is significant: major platform players (GitHub, Atlassian, Linear) could integrate AI testing assistance directly into developer workflows. However, the technical depth required to make AI-driven test execution reliably stable across diverse production applications is a 12-18 month head start advantage for a focused team.

The mobile parity is a differentiation vector competitors have not fully addressed. Most AI testing tools cover web; mobile remains largely manual.
## 9. Expansion Path

Natural expansion directions: (1) Full quality intelligence platform -- not just test execution but coverage analysis, risk scoring per commit, and historical regression pattern mapping. (2) Agent-authored tests -- instead of engineers writing plain-English instructions, Momentic's agent reads the application and generates test plans automatically. (3) Expand into performance testing, accessibility auditing, and security scanning, bundling AI-powered quality coverage into a comprehensive suite. (4) Enterprise platform play -- compliance-grade testing documentation for regulated industries (fintech, healthcare), integration with JIRA and Linear for bug tracking, and org-level analytics dashboards. (5) IDE integration to shift testing left into the development workflow, competing with GitHub Copilot's testing features.

## 10. What Is Missing from Public Data

The key unknowns are retention and expansion economics. The 100+ team customer number is strong social proof, but without knowing annual revenue per customer, net revenue retention, or churn rate, the business quality is impossible to assess. The mobile product's maturity versus the web product is unclear -- whether web and mobile is fully equivalent or whether mobile is in a lighter-capability state. The competitive intensity of the space is underappreciated publicly; several well-funded competitors are building nearly identical value propositions, and differentiation will ultimately come down to execution quality and distribution rather than technology alone. The founder backgrounds are strong (Wei-Wei Wu's founding engineer experience at Nashi, Jeff An's infrastructure work at Google and Robinhood) but neither has prior founder-to-scale experience, which may limit enterprise sales velocity.

## 11. Founder Interview Questions

1. You have 100+ customers including Notion, Xero, and Webflow -- what is your median ARR per customer, and what does your net revenue retention look like at 12 months?
2. The agentic testing space is crowded: Meticulous, Reflect, Octomind, and others are all claiming similar capabilities. What specifically do customers say when you ask why they chose Momentic over the closest alternative?
3. How do you handle applications with heavy client-side rendering, dynamic content, or authenticated flows that require complex session management -- where does the agent still struggle in 2026?
4. The mobile testing market has historically required separate tooling and expertise. How did you build mobile parity, and how are mobile-first vs. web-first customers different in terms of test complexity and pricing?
5. AI triage of test failures is a key feature -- what is your false-negative rate (genuine regressions flagged as flaky) and what happens when the agent mislabels a real bug as a false positive?
6. GitHub Copilot, Cursor, and other AI coding tools are expanding into testing; Microsoft is building AI testing into GitHub Actions. What is your 18-month moat against platform-native integration that comes free with existing developer tools subscriptions?
7. You raised $15M in November 2025. What milestone unlocks the next round, and what does the path to $20M ARR look like from your current base?
8. Do customers run Momentic tests as a replacement for their existing Playwright/Cypress suite, or as a complement? And which customers are most successful -- those who replace entirely or those who add Momentic on top?
9. Enterprise testing in regulated industries (fintech, healthcare) requires audit trails and compliance documentation. Is this a market you are actively pursuing, or deliberately avoiding?
10. How do you think about the long-term competitive equilibrium: does AI testing become a commodity feature embedded in every CI/CD platform, or is there a durable, defensible position for a specialized quality intelligence company?