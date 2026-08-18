# Fastshot (fastshot.ai) — VC Analyst Investment Memo

**YC Batch:** F25
**Headquarters:** San Francisco, CA
**Category:** No-Code AI / Mobile App Builder / Developer Tools
**Team:** 3 founders (Dmitry Fatkhi, Elvira Dzhuraeva, Alexander Sukhanov)
**Website:** https://www.fastshot.ai/
**YC Partner:** Tom Blomfield
**Data Confidence:** Medium — website accessible, 10,000+ builders claimed, product clearly described; no public revenue figures

---

## The Industry Reality and Underlying Pain

Mobile apps are the primary distribution layer for consumer-facing digital businesses. Every restaurant that takes reservations on a phone, every wellness brand that wants to retain users, every solopreneur with a recurring-service concept — they all need a native iOS and Android app if they want to participate in the most valuable segment of the consumer attention economy. The App Store and Google Play generate hundreds of billions of dollars in commerce annually; reaching those channels requires native applications.

Building a native mobile app, however, is among the most technically intensive software development tasks available. A production-quality iOS and Android app requires not just a front-end but: platform-specific UI conventions for both operating systems, state management, navigation patterns, push notifications, background refresh, in-app purchases via platform-specific payment APIs, deep links, authentication (Apple Sign-In, Google Sign-In), local storage, network handling with offline support, App Store review compliance (a non-trivial, frequently-changing requirement), and ongoing maintenance as each iOS and Android version changes platform APIs. This is a year-long engineering project for a team of two experienced mobile developers before the product-specific work even begins.

The cost of this has historically excluded the long tail of app ideas from ever being built. A solo creator who wants a habit-tracking app for their 5,000 newsletter subscribers cannot hire two mobile engineers at $200,000/year each. A local fitness studio owner who wants their own branded app cannot spend $80,000 on an agency build. A non-technical entrepreneur with a genuinely differentiated app concept has been blocked from the mobile market by a skills and capital barrier that has no equivalent in web, where Webflow, Squarespace, and now Lovable have successfully democratized creation.

The no-code mobile tools that have existed (FlutterFlow, Adalo, Thunkable, Glide) have tried to bridge this gap and consistently failed to fully deliver. Their fundamental problem is that they generate apps that do not meet the quality bar that the App Store, Google Play, and end users actually require. Apps built on proprietary no-code runtimes frequently fail App Store review for non-compliance with platform guidelines. The UI performance is noticeably inferior to native apps. Access to native device capabilities is limited or absent. Developers who have tried these tools report that the gap between the builder and a ship-ready native app remains large enough to require significant engineering work to close.

The market has been waiting for a tool that generates code — actual, standards-based, developer-extendable code — of sufficient quality to pass App Store review and run like a native app. Fastshot is the first serious attempt to provide that using AI code generation.

---

## Why This Problem Deserves a Company, and Why Now

The mobile no-code market has been attempted for over a decade with limited success. What makes the current moment different is a combination of three factors that did not coexist previously.

First, AI code generation has crossed a quality threshold for mobile-specific code. React Native and Expo are mature, well-documented frameworks with extensive training data in LLM pretraining. The ability to generate a complete, functional, App Store-ready React Native project from a natural language description — with navigation, auth, data persistence, platform-specific UI conventions, and proper error handling — has only recently become technically feasible at production quality.

Second, the Lovable/Bolt model has validated the demand for AI-powered idea-to-working-app creation in the web domain. Lovable reportedly reached $50M ARR in its first year. This proves that the market for describe-it-get-a-working-product exists and is enormous. The mobile equivalent of Lovable has not been built. Fastshot is building it.

Third, the founding team has directly relevant credentials. Dmitry Fatkhi spent nine years building AI agents and Core ML/GCP infrastructure at Google and Cisco — he has built the kind of AI systems that Fastshot's multi-agent architecture relies on. Elvira Dzhuraeva spent four years as a Senior PM on AI developer tools at Google, including work on large language models and the infrastructure developers use to build with them. Alexander Sukhanov was a Staff Engineer at Cisco Meraki designing cloud-native systems and taught Decentralized Applications at Stanford. Together, they have over two decades of production AI and infrastructure experience at companies serving hundreds of millions of users. Tom Blomfield as YC partner (founder of Monzo) brings product intuition for mobile-first consumer experiences that is directly relevant.

## What Customers Did Before

The aspiring mobile app creator without engineering skills had five options before Fastshot, all leaving a large gap between intent and outcome:

1. **Hire a mobile development agency.** Standard quotes for an MVP range from $50,000 to $200,000+, with a 3-6 month timeline. For most small business owners and solopreneurs, this is economically impossible. For those who can afford it, the agency relationship often produces a product that needs ongoing engineering support they cannot continue to fund.

2. **Hire a mobile developer.** Annual salary of $150,000-250,000 for a mid-level mobile developer. Requires managing a technical employee, onboarding, and the risk of dependence on a single engineer who can leave. Not viable for any but the most funded early-stage startups.

3. **Use existing no-code mobile tools (FlutterFlow, Adalo, Thunkable, Glide).** These tools democratize the design and layout process but produce apps with significant limitations: proprietary runtimes that fail platform compliance checks, performance that users notice, and feature walls that appear the moment a builder needs anything outside the predefined template set. Many users report spending weeks getting an app to 80% and then spending months trying to get the last 20%.

4. **Use web-first AI tools (Lovable, Bolt.new, Cursor).** These are excellent for web applications and responsive mobile web, but they do not produce native iOS and Android apps. A web app and a native mobile app are fundamentally different products — native apps have access to device hardware, App Store distribution, better performance, and offline capability that web apps cannot fully replicate.

5. **Learn React Native yourself.** A viable path for technical founders, but typically a 3-6 month learning curve before producing anything production-quality, and ongoing effort to stay current with Expo SDK updates and platform API changes.

---

## Product Mechanics

Fastshot's technical architecture is built on a multi-agent system where different AI models (Anthropic Claude, Google Gemini, and Nano Banana — likely a specialized small model) handle different aspects of the build process concurrently: design generation, asset creation, store metadata, and application functionality.

The four-step workflow:

1. **Describe:** User inputs their app idea in plain language. No coding, no wireframing required.

2. **Design and brand:** Fastshot generates UI designs, branding, and visual assets. The user reviews mockups and iterates on design decisions before any code is written. This is a critical UX insight: let the non-technical user make aesthetic decisions in a visual medium, not in code.

3. **Build:** Fastshot converts the approved design into a real React Native / Expo project. The output is a complete codebase that the user owns and can inspect, modify, or hand to a developer for extension.

4. **Deploy:** One-click submission to App Store and Google Play, with AI-generated store metadata (description, screenshots, keywords). Fastshot handles the submission mechanics that are notoriously complex and opaque for first-time App Store submitters.

**Backend infrastructure:** One-click Supabase provisioning gives the app a PostgreSQL database, authentication (including Apple Sign-In and Google Sign-In), and storage. This eliminates what is typically a weeks-long backend engineering task.

**Monetization:** One-click Adapty integration for in-app subscriptions, trials, and upgrades. One-click Google AdMob for ad monetization. A creator who builds an app and can immediately add subscription billing without touching code has a materially better business outcome than one who cannot.

**Technical foundation:** The choice of React Native + Expo is strategically sound. Expo is an industry standard that produces genuinely native iOS and Android apps, has comprehensive device API coverage, and has an active maintained ecosystem. Users own the source code, which means they are not locked into a proprietary runtime.

The 10,000+ builders using the platform is a meaningful traction signal at this stage.

---

## Key Wedge: True Native Output Plus AI-Quality Code

Every previous no-code mobile tool failed at the same point: the quality of the output did not meet the bar required for real-world deployment. Fastshot's critical differentiator is generating actual React Native / Expo code rather than running apps in a proprietary runtime.

This single architectural decision resolves the core failure mode of every competitor:
- **App Store compliance:** React Native apps built correctly pass App Store review. Proprietary no-code runtimes frequently fail.
- **Performance:** True native React Native performance is indistinguishable from hand-written native code for most app categories.
- **Extendability:** The output is a standard codebase. If the user eventually wants to hire a developer, they have a real codebase to hand over. This eliminates the vendor lock-in problem.
- **Feature ceiling:** React Native has access to the full native API surface of both iOS and Android. No-code runtime tools have access only to the features the platform vendor has pre-built connectors for.

The multi-agent architecture — different models handling design vs. functionality vs. metadata — is also architecturally important. Generating a beautiful UI requires different capabilities than generating correct state management code; using specialized models for each task produces better output than asking one model to do both.

## Customer Profile

**Indie entrepreneurs:** Solo creators and non-technical founders with app concepts who previously had no path to mobile. This is the largest potential segment by count — millions of people globally have app ideas and zero ability to execute them.

**SMBs and local businesses:** Restaurants, gyms, retailers, and service businesses that want a branded mobile presence rather than relying on third-party platforms. The value proposition is clear: own the customer relationship on mobile rather than renting it through Mindbody, DoorDash, or Yelp.

**Technical founders building MVPs:** Early-stage startup founders who need a mobile app for their MVP but want to allocate their limited engineering resources to differentiated backend work rather than standard mobile scaffolding.

**Solopreneurs and content creators:** Newsletter writers, Substack authors, course creators, and community builders who want to extend their audience relationship to a mobile channel. Subscription monetization (one-click Adapty) is particularly relevant for this segment.

**Secondary segment — developers accelerating prototyping:** Developers who use Fastshot not as a no-code replacement but as a rapid scaffolding tool — generate the initial structure and then customize the code.

---

## Business Model and Pricing

Fastshot is a SaaS subscription business. The specific pricing tiers are not publicly listed, but the business model logic is:

**Individual/creator tier:** Monthly subscription giving access to the core build workflow. Given comparable tools (Lovable charges $25-50/month, FlutterFlow charges $30-70/month), a similar range is likely.

**Pro tier:** Higher volume builds, more customization options, priority support. For SMBs and active entrepreneurs building multiple apps.

**Team/Agency tier:** For development agencies or product teams building apps for clients or multiple internal products. Likely per-seat or per-project pricing.

**Additional revenue streams:** The Adapty partnership (subscription billing for users' apps) and potential Google AdMob revenue share create platform revenue that scales with the success of the apps built on Fastshot — an attractive unit economics structure where Fastshot benefits from the commercial success of its users.

**Network effects:** 10,000+ builders means word-of-mouth from successful app launches creates organic growth. Every app that ships to the App Store and credits Fastshot is a marketing event.

---

## Competitive Landscape

| Competitor | Type | Gap vs. Fastshot |
|---|---|---|
| Lovable | Web app AI builder | Excellent for web; produces no native iOS/Android apps |
| Bolt.new | Web app AI builder | Same as Lovable — web only, no native mobile |
| Cursor | AI code editor | Requires coding ability; no design to app workflow |
| FlutterFlow | No-code mobile (proprietary runtime) | Proprietary Flutter-based runtime; steep learning curve; no AI-native build |
| Adalo | No-code mobile | Limited capability, not true native, App Store rejection issues |
| Thunkable | No-code mobile (block-based) | Block-based programming, not AI-generated; older architecture |
| Glide | No-code app platform | Data-driven apps from Google Sheets; not general purpose |
| BuildFire | Mobile app builder | Template-based, limited customization, not AI-native |
| Native development | Full development | Requires years of expertise; months to build |

The most important competitive development is whether Lovable or Bolt extends to mobile native. If Lovable — with its rapid growth and existing user base — launched a mobile-native output in the next 6-12 months, it would be Fastshot's most dangerous competitive threat. Fastshot's response needs to be either a quality advantage (apps that are meaningfully better) or a pace advantage (ship features that make the tool indispensable before Lovable can catch up).

---

## What Is Missing from Public Data

- **Revenue/ARR** — 10,000+ builders is a user metric, not a revenue metric. Conversion from free usage to paid subscription and resulting ARR are unknown.
- **App Store submission success rate** — the most important technical claim to verify. What percentage of apps built with Fastshot successfully pass App Store review on the first submission?
- **Average app build time** — from describe to submitted to App Store, what is the actual wall-clock time?
- **Specific pricing tiers** — not publicly listed; important for understanding unit economics and average contract value.
- **Third co-founder clarification** — the about page mentions Alexander Sukhanov as CTO, but the YC profile lists only Dmitry Fatkhi and Elvira Dzhuraeva as founders. Clarifying the team structure would be useful.
- **Nano Banana model** — referenced as a component of the multi-agent architecture but undocumented publicly.
- **Cisco and Adobe logos** — these companies appear in the image assets. Are these customers using Fastshot for internal apps, reference accounts from founders' networks, or something else?

---

## Expansion Path

**Phase 1 (current):** Establish Fastshot as the default tool for non-technical entrepreneurs who want native mobile apps. Build from 10,000 to 100,000 active builders. Prove the App Store submission success rate as a quantifiable differentiator.

**Phase 2:** Expand the developer audience — technical founders and development agencies who want to accelerate mobile development. This segment has higher willingness to pay, lower churn, and can be reached through developer community channels (Discord, Product Hunt, Hacker News).

**Phase 3:** Platform expansion — enable the community of apps built on Fastshot to benefit from shared infrastructure. Analytics, A/B testing, push notification infrastructure, and shared component libraries become platform features that lock in users and create switching costs.

**Phase 4:** Enterprise mobile — large companies that want to build internal mobile tools without standing up a mobile development team. The enterprise segment has larger contracts and longer retention but requires security certifications (SOC 2, MDM integration) and dedicated customer success.

**International expansion:** Mobile app creation is a global activity, but most no-code mobile tools are English-language and US-focused. A version of Fastshot tuned for regional App Store conventions — particularly for Chinese, Japanese, and Korean markets — would have significant addressable market with little competition.

**Template/marketplace ecosystem:** A community-generated library of industry-specific app templates (fitness, e-commerce, booking, delivery, social) that users can launch and customize would accelerate time-to-first-app and create a community distribution flywheel.

## Ten Founder Interview Questions

1. The most important claim for Fastshot is true native iOS and Android apps ready to ship to the App Store. What is the actual App Store first-submission approval rate for apps built with Fastshot, and what are the most common rejection reasons when apps are rejected?

2. 10,000+ builders is compelling early traction. What percentage of those 10,000 are on paid plans, what is the average revenue per user, and what is the monthly growth rate of both builders and revenue?

3. Lovable reached an estimated $50M ARR building for web. Is mobile harder or easier than web for this product category? What are the specific technical challenges in mobile that web AI builders do not face, and how have you solved them?

4. The multi-agent architecture — Claude + Gemini + Nano Banana — is an interesting design choice. What specifically does each model handle, why is a multi-model approach better than using a single best model for everything, and what is Nano Banana?

5. Dmitry, you spent nine years at Google and Cisco building AI infrastructure. What did you learn about AI system reliability at scale — specifically about how to handle the cases where the AI-generated code is wrong — that you are applying to Fastshot's code generation quality?

6. Elvira, you were a Senior PM on AI developer tools at Google. How do you think about the product design challenge of making a tool that produces great results for a non-technical user who cannot evaluate the quality of the code being generated? What does good look like to a user who cannot read React Native?

7. The Adapty one-click subscription integration and AdMob monetization are smart features for the creator segment. What percentage of apps built on Fastshot have activated monetization, and are the monetization features driving meaningfully better retention than non-monetized apps?

8. Tom Blomfield (Monzo founder) is your YC partner. How specifically has his mobile product experience influenced how you are building Fastshot? Is he a regular advisor, and how does he think about the product?

9. What happens when a Fastshot user's app needs a feature that Fastshot cannot currently generate — a custom camera filter, a real-time collaborative feature, a specific payment integration? Does the user get stuck, or is there a handoff to a developer workflow that works in practice?

10. Your about page mentions Alexander Sukhanov as CTO (third co-founder), but the YC profile lists only Dmitry and Elvira. What is Alexander's formal role and equity position, and why is the team listed as 2 founders in some places and 3 in others?
