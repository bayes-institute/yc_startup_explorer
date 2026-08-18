# QualGent — Investment Memo

**Batch:** P25 (Spring 2025) | **Stage:** Seed | **Team:** 10 | **Location:** San Francisco, CA
**Tagline:** AI Mobile App Quality Assurance Tester

---

## 1. Industry Reality and Underlying Pain

Software quality assurance has not scaled with software production. For most of the last decade, the gap was manageable: engineering teams had limited throughput, and QA could keep pace with a combination of automated unit tests, integration test suites, and manual QA testers. The arrival of AI coding assistants changed the equation fundamentally. Engineers using Cursor, Claude Code, Windsurf, and similar tools are shipping features three to five times faster than they were in 2022. The QA bottleneck — always present, always uncomfortable — has become the primary constraint on mobile release velocity.

The mobile-specific version of this problem is uniquely severe. A mobile app does not run in one environment; it runs across thousands of device-OS-screen size-language combinations simultaneously. An iOS app might behave perfectly on an iPhone 16 Pro running iOS 18.3 and crash on an iPhone 12 running iOS 17.4. A checkout flow might work flawlessly in English and break in Arabic due to right-to-left text handling. Manual QA testers cannot cover this matrix comprehensively; test automation scripts written before AI coding became prevalent are fragile and rapidly go stale as AI agents rewrite the interfaces they depended on.

The consequences of mobile quality failures are direct and quantifiable: one-star reviews citing crashes, ratings that drop from 4.7 to 4.2 in a week, churn from users who encounter broken checkouts, and App Store rejections that delay time-to-market. QualGent points to the Sonos mobile app debacle as a canonical example of what happens when a software update ships with critical quality gaps — catastrophic customer response and lasting brand damage.

---

## 2. Why This Problem Deserves a Company Now

The timing argument is compelling and well-articulated by the founders. AI coding tools have created a structural mismatch: software production speed has increased dramatically, but verification speed has not. If anything, AI-generated code is harder to test with traditional methods because AI agents write code that is theoretically correct but untested against real device behavior, and the tests the same agents write are often overfitted to the code they just generated rather than independently constructed.

Two additional forces accelerate the opportunity:

First, the mobile ecosystem is becoming more complex, not less. The proliferation of foldable devices, new form factors (AR/XR headsets, large-format phones), and new OS behaviors (iOS background execution policies, Android scoped storage) means that the surface area of potential failure is expanding even as teams try to ship faster.

Second, the shift to agentic development creates a new integration point that QualGent has recognized: AI coding agents (Claude Code, Cursor, Copilot Workspace) can natively consume a testing tool that speaks MCP (Model Context Protocol). DevLoop, QualGent's developer-facing product, plugs directly into these coding agents, making QA a natural part of the agentic development loop rather than a separate workflow that requires a human to initiate.

---

## 3. What Customers Did Before

Mobile QA before QualGent involved some combination of:

- **Manual QA testers:** Expensive, slow to scale, culturally resistant to keeping up with rapid AI-assisted development. Teams routinely skipped or abbreviated QA under release pressure.
- **Appium/Espresso/XCTest-based automation:** Script-based test frameworks that require significant engineering investment to maintain, break easily when UI changes (which is constantly when AI agents are rewriting interfaces), and cannot exercise real device diversity comprehensively.
- **Firebase Test Lab / BrowserStack / Sauce Labs:** Cloud device farms that provide real device access but require test scripts as input — they solve the device matrix problem but not the test authoring and maintenance problem.
- **Crashlytics and similar observability tools:** Reactive, not preventive. They catch crashes after users experience them, not before.
- **Beta programs (TestFlight, Google Play beta):** Human beta testers who find some real-world issues but cannot provide the systematic coverage or the reproducibility that a QA system requires.

The fundamental weakness of all these approaches is that they require human QA engineers to write and maintain tests. QualGent's bet is that AI can assume that role — not just as a test runner but as a test designer that understands app behavior from observation rather than from scripts.

---

## 4. Product Mechanics

QualGent has built a three-product system designed to cover the entire QA loop:

**TrustLoop (shift-right bug capture):**
Real sessions from team members, beta testers, or QA staff are captured with full context — video, device specs, OS version, region, screen flow, reproduction steps, and screenshots. TrustLoop converts these sessions into structured reports and, critically, into reusable test cases. The output routes directly to Notion, Jira, Linear, or Slack. This replaces the messy Slack thread and vague Jira ticket with a reproducible, structured bug that has a corresponding test case attached. The compounding value: every real bug becomes durable QA coverage.

**DevLoop (shift-left agent-native testing):**
AI coding agents can invoke DevLoop through MCP to test app behavior on real devices and simulators before code reaches a human reviewer. The agent can tap, swipe, inspect, and validate flows — testing what users actually experience rather than what the code theoretically does. Integrations exist for Claude Code, Cursor, and Copilot Workspace. This is the most strategically novel product: it embeds QA directly into the agentic development workflow, catching regressions at commit time without requiring a human QA step.

**QualGent Enterprise (orchestration and fan-out):**
For teams with complex QA needs, Enterprise routes test requests to the optimal verifier — AI agents for speed, human testers for judgment, real devices for fidelity, simulators for coverage — and aggregates results into a release-readiness dashboard. This is the orchestration layer that makes the other two products work at scale.

The system's architecture is notable for its multi-agent design: it uses vision-language reasoning for UI interpretation, deterministic execution engines for reproducible test runs, and structured tool usage to make agent behavior auditable and predictable — not a prompt-wrapped wrapper around an LLM.

---

## 5. Key Wedge and Differentiation

QualGent's most important wedge is its position in the agentic development workflow. By building MCP integrations for Claude Code and Cursor — the tools engineers are already using daily — QualGent becomes a dependency within the development loop rather than an external QA step. Switching costs accrue from day one.

The second wedge is the closed-loop learning architecture. Bugs captured by TrustLoop become test cases in DevLoop; test results from DevLoop feed back into release-readiness scoring in Enterprise. Every release makes the next release smarter. This is structurally different from a test script library, which is static until an engineer manually updates it.

The third wedge is the founders' credibility and positioning. Shivam Agrawal and Aaron Yu built and shipped Android XR's 3D system UI at Google — a product that required exactly the kind of device-matrix QA complexity QualGent is solving. They were the engineers who felt this pain directly, not founders who discovered it through customer interviews. That domain depth matters when selling to engineering teams that will immediately probe for technical understanding.

---

## 6. Customer Profile

The immediate buyer is an engineering leader (VP of Engineering, Director of Mobile, Engineering Manager) at a company with a mobile-first or mobile-critical product. Secondary buyers are QA leads or heads of product who are responsible for release quality but do not have enough QA headcount to keep up with development pace.

The ideal early customer has all of the following: a mobile app with significant user-facing consequences from quality failures (consumer fintech, e-commerce, health, gaming, education), an engineering team already using AI coding tools, and a QA bottleneck that is visibly costing either release velocity or user satisfaction ratings.

QualGent cites a customer who reached the top 3 in the Education category on the App Store by improving quality with QualGent — a reference case that is credible and specific enough to be useful in early-stage sales.

---

## 7. Business Model and Pricing

No public pricing is available. The most natural model for this product set is:

- **SaaS subscription by product tier:** TrustLoop as a lower-cost entry point for teams that want structured bug capture; DevLoop at a mid-tier for agentic development teams; Enterprise at the high end for complex QA orchestration needs.
- **Seat-based or team-based pricing:** Common for developer tools, with pricing tied to number of developers or QA testers using the platform.
- **Device-time or test-run pricing for Enterprise:** Given the compute cost of running real device tests at scale, some consumption-based component may apply.

The multi-product architecture is smart for revenue: it allows QualGent to land with TrustLoop (low friction, immediately useful) and expand to DevLoop and Enterprise as the team's needs grow.

---

## 8. Competitive Landscape

The mobile testing market is large and fragmented:

- **Traditional automation platforms (Appium, Espresso, XCTest):** Open-source frameworks with no AI layer; require significant engineering maintenance.
- **Cloud device farms (BrowserStack, Sauce Labs, Firebase Test Lab):** Provide real device access but not test intelligence; do not eliminate test authoring burden.
- **AI testing startups (Functionize, testRigor, Meticulous.ai):** Web-focused; limited mobile-specific capability.
- **Maestro:** Mobile UI testing framework with simpler syntax than Appium; popular but not AI-native.
- **Waldo, TestFlight/Fastlane:** Mobile-specific but limited in AI capability.

QualGent's most dangerous competitor is one of the large developer tooling platforms — GitHub (owned by Microsoft), Atlassian, or JetBrains — deciding to build AI QA natively into their development workflow. The MCP integration strategy partially addresses this by making QualGent the MCP server that feeds into whatever IDE the engineer is using, rather than competing with the IDE itself.

---

## 9. Expansion Path

- **Near-term:** Win the agentic development QA use case. As Claude Code, Cursor, and similar tools become standard, being the QA layer those agents call becomes a durable position. The MCP integration is the right mechanism to establish this.
- **Medium-term:** Expand from mobile to web and desktop. The underlying multi-agent architecture — observe UI, execute flows, evaluate correctness — generalizes beyond mobile. The iOS/Android specificity is a wedge, not a ceiling.
- **Long-term:** Become the verification infrastructure layer for the AI-coded software era. As AI agents write more code, the need for an AI layer that verifies behavior before deployment grows proportionally. QualGent's vision — closing the loop on software creation — positions them as infrastructure, not tooling.

International expansion (mobile-first markets in Southeast Asia, India, Latin America) and vertical expansion into enterprise software QA (Salesforce implementations, SAP integrations) are further growth vectors.

---

## 10. What Is Missing from Public Data

- Revenue figures and growth rate are not available. P25 stage suggests very early revenue; understanding whether there is meaningful recurring revenue or mostly pilots is important.
- The specific number of paying customers and their identity beyond the Education category reference is unknown.
- How does the vision-language reasoning component handle novel or redesigned UIs? In a world where AI agents constantly refactor interfaces, the visual understanding system needs to generalize rather than memorize UI state.
- What is the cost structure of running real-device tests at scale, and how does QualGent manage the economics of device farm access?
- Is DevLoop genuinely used by coding agents in production, or is it more aspirational at this stage? The MCP integration exists on paper; the question is actual usage data.

---

## 11. Founder Interview Questions

1. You have a reference customer who reached top 3 in Education on the App Store with QualGent — can you share more about what specifically changed in their QA process and what measurable improvement in app quality drove that ranking?

2. DevLoop is positioned as the QA layer for AI coding agents via MCP. Do you have real usage data of coding agents invoking DevLoop in production development workflows, or is MCP integration more of a technical capability waiting for adoption?

3. The multi-agent architecture — vision-language reasoning plus deterministic execution — is a strong technical claim. Walk me through how it handles a UI that has been partially redesigned by an AI coding agent between test runs. How does it avoid false failures from legitimate UI changes?

4. What is your current ARR and how many paying customers do you have? Are they primarily on TrustLoop, DevLoop, or Enterprise?

5. Shivam, you describe shipping Android XR's system UI in one-fifth the time it took Apple to launch VisionOS. What was the QA infrastructure that made that speed possible, and how does QualGent replicate or improve on that approach for teams that do not have Google's resources?

6. The biggest near-term competitor risk is Microsoft embedding AI QA natively into GitHub Actions or VS Code — how does your MCP strategy protect you against that scenario?

7. What is the average time from a customer signing to first meaningful QA run on their app, and what are the biggest friction points in onboarding?

8. You describe TrustLoop turning captured sessions into reusable test cases — how does that test case generation actually work, and what is the false-positive rate when those tests are re-run against a modified codebase?

9. What are the device types and OS versions where your vision-language UI understanding performs least reliably, and how are you addressing those gaps?

10. Where do you see the company in 18 months — product, customer count, and revenue — and what is the single most important thing that has to go right between now and then?