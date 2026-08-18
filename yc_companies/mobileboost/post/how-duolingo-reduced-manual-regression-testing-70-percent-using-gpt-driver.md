# How Duolingo reduced manual regression testing by 70% using MobileBoost | MobileBoost Blog

**URL:** https://www.mobileboost.io/post/how-duolingo-reduced-manual-regression-testing-70-percent-using-gpt-driver
**Description:** How Duolingo replaced brittle automation and cut 70% of manual regression testing using MobileBoost's goal-oriented, natural-language approach across dynamic mobile flows.

---

## How Duolingo reduced manual regression testing by 70% using MobileBoost

Christian Schiller
2025-02-10
4 min

### Challenge

Duolingo operates a highly iterative mobile product with frequent feature updates, experiments, and A/B tests. This creates a constantly shifting UI, where the next screen a user sees is often unpredictable.

Before MobileBoost, regression testing required significant manual effort. QA teams spent substantial time validating weekly releases, running through complex user flows across multiple variants to ensure product quality.

Traditional automation struggled in this environment. Tests relied on deterministic flows and exact UI expectations, which frequently broke due to:

Feature variability and experimentation
Dynamic user paths
Frequent UI changes

Attempts to automate these flows led to brittle tests that required constant updates. As a result, manual testing remained the primary method for validating complex user journeys.

### Solution

The team needed a solution that could:

Handle non-deterministic, multi-path user flows
Be maintainable by non-engineers
Reduce the time spent on repetitive regression testing

Duolingo adopted MobileBoost to shift from deterministic, step-by-step automation to goal-oriented testing using natural language.

Instead of scripting exact UI interactions, tests were written as high-level objectives, such as progressing through a lesson until a specific outcome is reached. MobileBoost interprets each screen dynamically and determines the appropriate actions to achieve the goal.

This approach allowed tests to adapt to:

Different UI variants and A/B test conditions
Changing navigation paths
Dynamic content and user states

### Results

MobileBoost significantly reduced the need for manual regression testing. Duolingo reported up to a 70% reduction in manual regression workflows, freeing QA teams to focus on higher-value tasks such as bug validation and feature testing.

Validation speed improved substantially. Regression workflows that previously required several hours of manual effort could now be reviewed in minutes by analyzing recorded test runs, dramatically reducing time-to-feedback.

Test creation also became faster and more accessible. Core regression scenarios were defined within hours using natural language, enabling broader participation across the team and reducing reliance on specialized automation engineers.

Most importantly, the team was able to automate flows that were previously considered too complex due to variability and branching logic. By shifting from deterministic assertions to goal-oriented validation, MobileBoost enabled reliable testing in a highly dynamic product environment.

Overall, MobileBoost transformed regression testing from a manual, time-intensive process into a faster, more scalable workflow aligned with Duolingo's rapid iteration cycle.

"Rather than manually running through workflows that took hours, we can now review them in minutes."

— Natalie Glance, Chief Engineering Officer, Duolingo

### Scale mobile QA with your code velocity.
