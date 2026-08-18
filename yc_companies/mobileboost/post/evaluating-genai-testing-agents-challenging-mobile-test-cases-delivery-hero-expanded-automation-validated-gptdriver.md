# Evaluating GenAI testing agents for challenging mobile test cases: How Delivery Hero expanded automation coverage and validated MobileBoost | MobileBoost Blog

**URL:** https://www.mobileboost.io/post/evaluating-genai-testing-agents-challenging-mobile-test-cases-delivery-hero-expanded-automation-validated-gptdriver
**Description:** How Delivery Hero automated 8/8 challenging test scenarios with MobileBoost, achieving 3×–8× more coverage than alternative tools across map interactions, push notifications, and cross-app flows.

---

## Evaluating GenAI testing agents for challenging mobile test cases: How Delivery Hero expanded automation coverage and validated MobileBoost

Christian Schiller
2025-12-20
5 min

### Challenge

Delivery Hero's Mobile Infra team set out to evaluate GenAI testing tools to address a specific gap: test cases that were difficult or impossible to automate using traditional frameworks.

Map-based interactions (e.g. validating pickup/dropoff pins)
Push notifications across foreground/background states
Flows requiring actions outside the app (install, authentication)

These scenarios required significant manual effort during regression. For example, individual test cases could take ~10 minutes per run, adding up across releases and platforms.

Existing tools struggled with these categories due to limitations such as lack of local mocks, inability to handle dynamic UI, or poor integration with existing infrastructure. The team needed a solution that could automate these challenging scenarios while fitting into their current workflows.

### Solution

Delivery Hero ran a structured pilot comparing five GenAI testing tools across key criteria: coverage, integration, implementation effort, maintenance, and cost.

MobileBoost was integrated using its SDK, requiring no changes to the existing test infrastructure. Tests were authored using prompts and executed within the current CI setup, with support for local mocks and cross-platform execution.

The pilot focused on three categories of challenging tests:

Map-centric validation
Push notification handling
Cross-app and system-level flows

MobileBoost enabled automation across all three categories, while alternative tools only covered one or none. In total, 8 test cases were automated during the pilot, all running successfully in local environments.

The system also introduced features such as step caching and image-based validation, allowing tests to handle dynamic UI and visual elements more reliably.

### Results

MobileBoost demonstrated the ability to automate complex test scenarios that were previously manual or unreliable. During the pilot, all 8 targeted test cases were successfully automated, covering all three challenging categories.

In comparison, alternative tools automated only 1–3 test cases and failed to cover all categories, highlighting a significant gap in coverage capability.

The pilot also validated scalability potential. Based on the evaluated categories, Delivery Hero identified ~54 test cases that could be automated using MobileBoost, providing a clear path to expanding coverage beyond the initial pilot scope.

Reliability was validated through execution volume. Approximately 1,987 Android test runs and 33 iOS runs were executed during the pilot, with no infrastructure outages observed.

Some limitations were identified, primarily related to CI environment constraints (e.g. push notification delivery in Firebase Test Lab), rather than issues with MobileBoost itself. This indicated that further gains in coverage were achievable by addressing infrastructure constraints.

Overall, MobileBoost enabled Delivery Hero to:

### Scale mobile QA with your code velocity.
