# Revyl — VC Investment Memo

**Batch:** F24 | **Stage:** Seed | **Location:** San Francisco, CA | **Team:** 7 | **Founded:** 2024

---

## 1. Industry Reality and Underlying Pain

Mobile applications — iOS and Android — are the primary interface through which consumers interact with digital products. Yet mobile development has historically been the most painful, slowest, and least observable part of the software development lifecycle. The core problem is that mobile software runs on physical devices with specific hardware characteristics, OS versions, screen sizes, and interaction paradigms that cannot be faithfully emulated by desktop development environments. Unlike web development, where a developer can inspect the running application in a browser debugger with full state visibility, mobile development has historically required physical device access, complex simulator configurations, and a fragmented toolchain for build, test, and observability.

The resulting pain is multi-layered.

**Local machine dependency.** Mobile builds — particularly iOS builds that require Xcode on macOS — are tied to individual developer machines. If a developer is unavailable, their machine is unavailable. Onboarding a new developer requires configuring a local build environment that can take days. Teams in different time zones cannot easily share build state.

**Slow feedback loops.** A mobile developer iterating on a UI change must build the app, deploy to a simulator or device, navigate to the affected screen, and visually verify the change. This cycle takes 2–5 minutes per iteration, compared to sub-second hot-reload cycles for web. Over a full development day, the compounding cost of slow feedback is enormous.

**Test reliability and coverage.** UI testing on mobile is notoriously brittle. Traditional tools like XCUITest and Espresso require maintaining fragile selector-based scripts that break on any UI change. As a result, most mobile teams underinvest in automated testing and rely heavily on manual QA — an expensive, slow, and error-prone process.

**Observability gap.** After a release, understanding what users are actually experiencing requires stitching together crash reporting (Sentry, Firebase Crashlytics), analytics events (Amplitude, Mixpanel), and app store reviews. There is no equivalent of a web developer's Network tab or React DevTools for mobile — no living representation of what the app actually does across all its states and flows.

---

## 2. Why This Problem Deserves a Company Now

Two developments created the opening for Revyl's specific approach in 2024.

**AI coding agents reached mobile development.** Tools like Cursor, Copilot, and Claude Code are being used to write mobile application code at scale. But these agents face a unique problem: they can write code changes, but they cannot verify whether the change actually works in a running mobile application. A coding agent writing React Native or SwiftUI code has no way to see the resulting screen, interact with it, or validate that the change did not break an adjacent flow. This is the "missing runtime" problem — Revyl frames it exactly this way. Giving an AI agent access to a running mobile application on real cloud hardware is the enabling infrastructure layer that turns AI code generation from code completion into verified software delivery.

**Cloud device infrastructure became viable.** Running real iOS and Android devices in the cloud — not emulators, but actual physical device hardware accessible via API — was technically marginal three to four years ago. The combination of improved device farm management, reliable remote interaction APIs, and faster network connectivity made cloud-hosted real devices a production-grade option by 2023–2024.

**Mobile development teams are growing while tooling has stagnated.** The number of mobile developers globally is estimated at 6–8 million. Despite this, the mobile toolchain has seen far less innovation than web development tooling in the past decade. Developer experience in mobile remains dramatically inferior to web, creating an addressable market that has been under-served by tooling investment.

---

## 3. What Customers Did Before

Mobile teams historically addressed the build, test, and observability gaps through a patchwork of inadequate solutions.

**Local builds with physical device labs.** Enterprise teams maintained physical device labs — cabinets of iPhones and Android devices in various configurations — for testing. This required physical management, device provisioning, and someone to maintain the lab. Cloud device farms like AWS Device Farm and BrowserStack offered partial relief but were expensive, slow to interact with, and provided limited observability.

**CI/CD pipelines with simulators.** Most teams run automated tests in CI (GitHub Actions, Bitrise, CircleCI) against iOS simulators and Android emulators. Simulators are faster than physical devices but miss hardware-specific bugs, generate false negatives, and cannot accurately reproduce real-world performance characteristics. Test suites were brittle and coverage was systematically low.

**Manual QA.** The de facto standard for many mobile teams is manual testing by QA engineers or the development team itself. This does not scale with release cadence, introduces human inconsistency, and creates bottlenecks at every release cycle.

**Fragmented observability stack.** Teams assembled Crashlytics and Amplitude and screen recording and app store review monitoring. These tools report on different dimensions of the same experience without a unified view. Understanding the full state of what users are experiencing required manually correlating data across multiple dashboards.

**Cursor or GitHub Copilot for code, manual for verification.** The emerging pattern with AI coding tools is that developers use AI to write code but still manually verify on physical devices — a hybrid that is faster than fully manual development but leaves the verification loop unautomated.

---

## 4. Product Mechanics

Revyl describes itself as a "vertically integrated development platform for mobile teams" with four core functions: Build, Develop, Test and Verify, and Understand.

**Build in the cloud.** Mobile builds run on Revyl's cloud infrastructure rather than individual developer machines. This eliminates local machine dependency, enables parallel builds, and allows any team member (or AI agent) to trigger and access a build regardless of their local environment. For iOS teams constrained by macOS/Xcode requirements, this is particularly valuable.

**Develop against a live app.** Rather than iterating against static code or a simulator that must be rebuilt per change, Revyl provides a running application on cloud hardware that a developer (or AI agent) can interact with in real time. Changes can be pushed to the live running app and the result is visible immediately in the actual UI, not inferred from code.

**Test and verify.** Revyl's testing layer uses agent-driven verification — AI agents navigate the app through actual user workflows and verify that behavior matches expectations. This is explicitly distinct from traditional selector-based UI testing: the agent understands the visual interface and can describe what it sees, making tests more resilient to UI changes. The output is a test report with mobile evidence and performance data — visual proof that a specific workflow worked or failed, not just a pass/fail boolean.

**Atlas — living source of truth.** Atlas is Revyl's core differentiation on the observability dimension. Every build, test, and agent-driven verification run feeds Atlas, which continuously maps what the app actually does: every screen, every flow, every change, and every test result. Atlas is not static documentation; it is a runtime-updated product intelligence layer that reflects the application's actual behavior. This living source of truth framing addresses the perpetual documentation staleness problem that plagues mobile teams — by deriving the documentation from execution rather than asking humans to maintain it.

**Cursor integration.** Revyl has explicitly built an integration with Cursor (the popular AI coding IDE), meaning that when a developer asks a Cursor AI agent to modify mobile code, the agent can use Revyl to deploy the change to a cloud device, visually verify the result, and confirm whether it worked — completing the agentic software development loop for mobile.

The "Give your coding agent an iPhone" positioning is sharp and memorable. It reframes Revyl not as a testing tool but as essential infrastructure for agentic mobile software development.

---

## 5. Key Wedge and Differentiation

Revyl's primary wedge is the AI agent development use case — specifically, being the runtime layer that allows AI coding agents to verify mobile code changes. This is strategically well-timed: AI coding tools are proliferating rapidly, and mobile is the one major development surface where AI agents have the least ability to self-verify. Positioning Revyl as the infrastructure that makes AI-written mobile code verifiable puts the company at the center of a growing workflow that is becoming standard practice for development teams.

The secondary wedge is Atlas — the living runtime map of the application. No existing tool creates a continuously updated, execution-derived model of what a mobile app actually does. This is genuinely novel, and if well-executed, it creates a compelling retention flywheel: the more a team uses Revyl for builds, tests, and verifications, the richer Atlas becomes, and the more valuable it is as a source of truth for product, design, and QA stakeholders.

The founding team signals are strong: one co-founder previously worked on the dragoncrawl team at Uber AI — the internal tool used to crawl and understand Uber's own app UI at scale, a directly relevant technical background for building runtime app understanding. The Cursor integration as a distribution channel is a smart go-to-market move: Cursor has established a large and growing user base of developers, and being available as a plugin in Cursor's ecosystem provides organic discovery with an audience that is already adopting AI-assisted development.

---

## 6. Customer Profile

**Primary user:** Mobile software developers (iOS/Android/React Native/Flutter) at companies that ship mobile applications as a core product. The developer is experiencing frustration with slow build cycles, unreliable tests, or the inability to let AI coding agents verify mobile changes.

**Primary buyer:** Engineering manager or VP Engineering at a company where mobile is a primary delivery surface. Buying criteria: reducing time-to-ship, improving test coverage and reliability, enabling smaller teams to maintain mobile application quality at scale.

**Ideal customer profile:** B2C or B2B companies with 3–30 mobile developers where mobile is a core product (not a peripheral mobile wrapper), where release cadence is at least biweekly, and where there is organizational pressure to adopt AI-assisted development practices. Early reference customers appear to include Whop and Readwise (visible in website screenshots), suggesting the current customer base skews toward growth-stage consumer and prosumer products.

**Secondary customer:** AI coding tool users who want to extend their agentic coding workflow to mobile. This segment is self-selecting from the Cursor integration.

---

## 7. Business Model and Pricing

Revyl offers a free tier to start, which suggests a freemium or PLG model. Paid plans likely include the following.

**Cloud compute consumption.** Build minutes, device minutes, and test execution minutes are the natural usage metrics. Pricing is analogous to GitHub Actions (compute minutes) or AWS Device Farm (device session minutes).

**Per-seat SaaS.** A developer seat license covering access to the full platform — builds, cloud devices, test orchestration, Atlas — with tiered pricing based on team size and usage volume.

**Enterprise tier.** Self-hosted or dedicated cloud infrastructure for teams with compliance requirements (SOC 2, HIPAA) and SSO needs.

The free tier serves as an acquisition channel: individual developers discover Revyl through the Cursor integration or word of mouth, prove value on personal or side projects, and bring it into their organizations. This is the standard PLG motion for developer tools.

Annual contract value likely ranges from $2,000–$5,000 for small teams to $20,000–$100,000+ for larger engineering organizations, depending on build volume and team size.

---

## 8. Competitive Landscape

**Cloud device testing:**
- **AWS Device Farm / BrowserStack / Sauce Labs** — established device cloud providers with broad device coverage but minimal AI capability, limited observability, and no developer experience focus. These are infrastructure providers, not platforms.
- **LambdaTest** — similar positioning, growing rapidly with AI test generation features

**Mobile CI/CD:**
- **Bitrise / Codemagic / Runway** — mobile-specific CI/CD pipelines; focused on build and deployment rather than runtime understanding or AI agent integration

**Mobile observability:**
- **Firebase Crashlytics / Sentry** — crash reporting and error monitoring; event-based, not flow-based
- **FullStory / Smartlook** — session recording; passive observation, not verification or documentation

**Mobile testing AI:**
- **Sonar (mobile-specific AI testing)** — agent-driven mobile testing; most direct competitor on the test automation vector
- **Maestro** — open-source mobile UI testing framework with a growing community; no cloud execution or AI agent integration

Revyl appears to be uniquely positioned at the intersection of three trends: cloud-native mobile development, AI coding agent infrastructure, and runtime observability. No single competitor addresses all three. The risk is that AWS, BrowserStack, or a well-funded startup enters this specific intersection with more resources.

---

## 9. Expansion Path

**Deepen the AI agent runtime.** As AI coding tools proliferate, becoming the de facto mobile runtime for every major coding agent (Cursor, Copilot, Devin, Claude Code) would make Revyl foundational infrastructure. Each new AI coding tool integration is a distribution channel.

**Enterprise expansion.** Large enterprises (financial services, healthcare, retail) with mature mobile applications and compliance requirements are natural expansion targets once the platform achieves SOC 2 and supports on-premises deployment.

**Atlas as a product.** The living runtime map of an application is valuable beyond testing — for product management (understanding feature coverage), design (reviewing real running flows), and security (mapping the attack surface). Atlas could become a standalone product for mobile product intelligence.

**React Native and Flutter as growth vectors.** Cross-platform frameworks increasingly dominate mobile development. Deep integration with React Native and Flutter toolchains would accelerate adoption beyond the native iOS/Android base.

**Expand to wearables and embedded.** tvOS, watchOS, and Android Automotive represent adjacent platforms with similar build/test/verify challenges and no mature tooling.

---

## 10. What Is Missing from Public Data

- Specific customer count and ARR
- Technical details on how Atlas constructs and maintains the runtime map
- Reliability and accuracy metrics for agent-driven test verification — what is the false positive/negative rate?
- How Revyl handles iOS code signing and device provisioning in the cloud (a notoriously complex problem for iOS builds)
- Evidence of the Cursor integration's actual adoption and conversion rate
- Competitive win/loss data — who is Revyl most commonly displacing or supplementing?
- Total capital raised
- Team composition beyond the two founders

---

## 11. Founder Interview Questions

1. Atlas is described as a "living source of truth" that maps what the app actually does from runtime execution. How technically does Atlas construct and update this map — what signals does it consume, how does it handle app state complexity, and what does a useful Atlas output look like in practice for a real customer?

2. The Cursor integration is a clever distribution strategy. How many developers have connected Revyl to Cursor, and what does the activation and conversion funnel look like — are they building production apps with it, or mostly experimenting?

3. One of your co-founders worked on the dragoncrawl team at Uber AI, which built internal tooling for understanding Uber's app UI at scale. What specifically did you build there that informed Revyl's architecture, and what was the hardest problem you had to solve differently for a multi-tenant commercial product?

4. iOS builds in the cloud require handling Apple code signing certificates, provisioning profiles, and Xcode infrastructure. How are you managing this complexity for customers, and what are the failure modes that most commonly require intervention?

5. Agent-driven mobile test verification relies on the AI agent visually understanding the screen and describing what it sees. What is your accuracy rate on standard mobile UI elements versus complex custom components, and what happens when the agent misidentifies a UI state?

6. Whop and Readwise appear as customers based on your website imagery. What specific outcomes have they achieved — reduced QA time, faster release cycles, higher test coverage — and how did they quantify the value?

7. The developer tooling market has many incumbents with strong distribution (AWS, BrowserStack, GitHub). How are you thinking about building distribution in a market where enterprise buyers already have established vendor relationships in adjacent categories?

8. Your free tier and Cursor integration suggest a PLG-first motion. What does the path from a free individual developer to a paid team contract look like in practice — what triggers conversion, and how long is the typical conversion timeline?

9. Mobile development tooling has historically been under-funded relative to web development tools. What is your thesis for why now is the right moment to build the mobile development platform, and what would have prevented this from working two years ago?

10. If AI coding agents become significantly better at writing correct mobile code — reducing the frequency of bugs that need verification — does that make Revyl's test and verify layer less valuable, or does it create demand for more verification as agents write more code faster? How do you think about this dynamic?
