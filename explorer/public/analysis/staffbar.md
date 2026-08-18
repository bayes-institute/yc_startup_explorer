# Investment Memo: Superwall

**Company:** Superwall (superwall.com) -- YC slug: staffbar
**Batch:** S21 (YC Summer 2021)
**Stage:** Growth -- managing $1.6B+ in annual subscription revenue across 10,000+ apps
**Team Size:** 25
**Location:** New York City, NY
**Sector:** Developer Tools, Payments Infrastructure, Mobile Monetization
**Founders:** Brian Anglin, Jake Mor

---

## 1. Industry Reality and Underlying Pain

Consumer subscription apps on iOS and Android face a monetization problem that is simultaneously universal and systematically underserved by the existing tooling ecosystem. Every app that wants to charge for a premium tier must solve the same set of problems: presenting a paywall at the right moment in the user journey, experimenting to find which paywall design and pricing converts best, tracking who is subscribed and what they are entitled to access, handling subscription state changes (renewals, expirations, cancellations, refunds, pauses) reliably, and doing all of this across App Store, Google Play, and potentially web checkout simultaneously.

The engineering cost of doing this correctly from scratch is enormous. Server-side receipt validation with Apple and Google requires maintaining integrations with both stores' notification systems (App Store Server Notifications V2, Google Play Real-Time Developer Notifications), which are complex, update frequently, and fail in subtle ways if not maintained carefully. Entitlement computation -- determining in real time whether a given user should have access to premium features -- is stateful, distributed, and latency-sensitive. The A/B testing infrastructure for paywall experimentation requires both a no-code editing interface (so growth teams can build and iterate without engineering sprints) and a targeting engine (so different paywalls can be shown to different user segments based on subscription state, behavior, or cohort).

Most apps solve this inadequately: they build partial solutions that break at scale, buy multiple point-solution tools that do not integrate cleanly, or over-rely on RevenueCat for the backend while still lacking a serious experimentation layer.

---

## 2. Why This Problem Deserves a Company Now

The consumer subscription economy has matured to the point where paywall design and monetization strategy are genuine competitive differentiators. The difference between a mediocre paywall and an optimized one is not cosmetic: Cal AI ran 123 experiments and grew monthly revenue 3x+ in 10 months; Planner 5D lifted revenue per user 83% through price testing; multi-page onboarding paywalls convert 37% better than single-page paywalls (measured across 40M+ opens). These are not incremental improvements -- they are the difference between apps that achieve sustainable monetization and those that do not.

The timing is also driven by the proliferation of AI-assisted app development. Claude Code, Codex, and similar tools are enabling smaller teams (and solo developers) to build sophisticated consumer apps faster than ever. Each of those apps needs subscription infrastructure. Superwall's agent-first tooling -- MCP server, Claude Code skills, terminal-based paywall builder -- is deliberately positioned to capture the new wave of AI-native app developers who will build their subscription infrastructure alongside their app code.

The regulatory environment is also creating urgency: Apple's enforcement of the Digital Markets Act in the EU, the expansion of App2Web (external checkout from iOS apps), and the evolving legal landscape around App Store fees are creating opportunities for apps to diversify revenue channels. Superwall's support for web checkout and external billing systems positions it to help apps navigate this transition.

---

## 3. What Customers Did Before

- **RevenueCat:** The most common alternative -- a backend SDK that handles purchase validation and entitlements. RevenueCat does the backend well but has historically offered a thinner experimentation layer. Many Superwall customers likely migrated from RevenueCat when they outgrew its paywall experimentation capabilities.
- **Custom-built subscription stacks:** Larger apps (above roughly $1M ARR) have historically built their own receipt validation and entitlement infrastructure. This is expensive to build (6-12 months of engineering time) and expensive to maintain (requires staying current with Apple and Google notification API changes). Superwall's automated migration directly addresses this segment.
- **Adapty / Qonversion / Glassfy:** Smaller competitors in the RevenueCat space, each with similar functionality, none with Superwall's scale (10,000+ apps, $1.6B+ AUR) or experimentation depth.
- **Agency/consultant-managed monetization:** For apps at scale, hiring a growth agency or monetization consultant to advise on paywall strategy -- expensive, slow, and not systematic.
- **No paywall optimization at all:** The majority of apps that use RevenueCat or a custom backend do minimal paywall experimentation; they ship a single paywall and leave it. The opportunity cost of not optimizing is the largest untapped value pool Superwall is accessing.

---

## 4. Product Mechanics

Superwall operates as a complete, standalone subscription platform in two tightly integrated layers:

**Infrastructure layer (free at all scales):**
- Server-side entitlement computation based on App Store Server Notifications V2 and Google Play Real-Time Developer Notifications -- Apple and Google push subscription state changes directly to Superwall
- Purchase APIs with server-side receipt validation
- Standardized webhooks for downstream systems
- Real-time revenue analytics
- Direct SQL access to subscription data via Query API
- SDK support: iOS/Apple, Android, React Native, Flutter, Expo, Unity, Web -- all open source

**Paywall and experimentation layer (metered, free up to $10k/month attributed revenue):**
- No-code paywall builder accessible from the dashboard and from the terminal via MCP server
- A/B testing engine: multi-variate paywall experiments, targeting by subscription state and user behavior, no app release required to test or deploy
- Research database: 100M+ analyzed paywall views, 4,500+ A/B tests
- Retention tooling: free trial reminders, cancellation surveys, decline recovery offers, win-back paywalls, Apple Retention Messaging on cancel screen, automated refund protection
- App2Web: external browser checkout from iOS paywalls, enabling revenue outside Apple's 30% commission
- Agent tooling: MCP server, Claude Code/Codex agent skills, embedded dashboard CLI

The pricing model is architecturally elegant: the infrastructure layer is the customer acquisition engine (free to any app regardless of revenue), and the paywall layer is the monetization vehicle (1% of paywall-attributed revenue above $10k/month). This means Superwall is genuinely aligned with the app's growth -- they only earn when the paywall drives revenue.

---

## 5. Key Wedge and Differentiation

The primary wedge is the free infrastructure tier. By making the subscription backend free at any scale, Superwall removes the cost barrier that would otherwise make smaller apps choose a competing backend. The network effect of 10,000+ apps means Superwall has more paywall performance data than any competitor -- 100M+ analyzed paywall views and 4,500+ A/B tests create a proprietary research corpus that smaller platforms cannot replicate.

The secondary wedge is integration depth: Superwall is described not as running on top of another subscription platform but as replacing it entirely. The largest apps on Superwall -- including Cal AI at $43.7M ARR -- run their entire subscription stack on Superwall with no second backend. This creates significantly deeper switching costs than a paywall overlay tool sitting on top of RevenueCat.

The tertiary and increasingly important wedge is agent tooling. Superwall has explicitly invested in first-class tooling for AI coding agents: MCP server, Claude Code skills, terminal-based paywall builder. As AI-native app development becomes the norm, developers who build apps with Claude Code will reach for Superwall's SDK in the same workflow that generated their app code.

The experimentation research corpus -- 4,500+ A/B tests, 100M+ views -- is a genuine defensible asset. No competitor at comparable scale publishes this data, and the proprietary signal about what paywall designs, pricing structures, and messaging converts in which contexts is extremely valuable for accelerating new customers' experimentation programs.

---

## 6. Customer Profile

Superwall serves two primary segments:

**Scale apps ($1M-$50M+ ARR consumer subscription apps on iOS/Android):** Companies like Cal AI ($43.7M ARR on Superwall), Planner 5D, and others that have outgrown RevenueCat's experimentation layer or are migrating from custom-built backends. These customers care deeply about paywall conversion rate, have dedicated growth or monetization teams, and run experiments aggressively. The top 10 apps represent $134M+ in annual subscription revenue.

**Emerging consumer apps (pre-$1M ARR, often AI-native apps):** Developers building new consumer apps -- increasingly built with AI coding tools -- who adopt Superwall's free infrastructure tier early and grow into the metered paywall product as revenue scales. The free tier creates a massive funnel of early-stage apps, some fraction of which will become significant revenue contributors.

The customer profile is explicitly consumer mobile and web: Superwall does not serve enterprise SaaS, virtual currency systems, ad revenue models, or Amazon/Roku storefronts. The focus is deliberate and creates product depth within the consumer subscription surface.

---

## 7. Business Model and Pricing

The pricing model is elegant and worth analyzing carefully:

- **Subscription infrastructure:** Free at any scale. No per-event fees, no revenue threshold, no charge for entitlements, webhooks, analytics, or SQL access.
- **Paywall product:** Free up to $10k/month in paywall-attributed revenue. Above that threshold: 1% of paywall-attributed revenue only. An app with $50k/month total subscription revenue but no Superwall-rendered paywalls pays $0.

The critical distinction is paywall-attributed revenue versus all subscription revenue. Competitors who charge a percentage of all managed revenue (RevenueCat historically charged 1% of ARR above a free tier) effectively penalize apps for growing. Superwall only charges for revenue it helped earn -- a fundamentally different alignment.

At $1.6B+ in annual revenue managed across 10,000+ apps, even if paywall-attributed revenue is a subset of total managed revenue, the commercial scale is significant. The Cal AI relationship alone -- $43.7M ARR -- represents meaningful revenue at 1% of paywall-attributed revenue.

The business model implies two growth levers: (1) number of apps on the platform (more apps, more potential paywall revenue), and (2) paywall optimization results (better-performing paywalls mean more revenue through Superwall paywalls, and Superwall takes 1% of that upside).

---

## 8. Competitive Landscape

**Primary competitors:**

- **RevenueCat:** The dominant player -- estimated at several hundred thousand apps. RevenueCat has stronger brand recognition, a larger ecosystem, and has recently added paywall experimentation features. Superwall's differentiation is the free infrastructure tier, the deeper experimentation engine, and the standalone (no-second-backend-required) architecture.
- **Adapty / Qonversion:** Smaller competitors with similar positioning to RevenueCat; less of a threat at the scale Superwall operates.
- **Custom-built solutions:** Large apps at $10M+ ARR often have custom receipt validation and entitlement infrastructure. Superwall's automated migration capability directly targets these.
- **Stripe (Billing):** For web subscriptions, Stripe is an option, but Stripe does not handle App Store or Google Play entitlements natively.

**Indirect competitors:**

- **Apphud / Purchasely:** European-origin competitors with similar feature sets; less market presence in the US.
- **Apple StoreKit 2 / Google Billing Library:** The native SDKs handle the transaction layer but not entitlement management, experimentation, or multi-platform coordination.

The competitive assessment: Superwall is competing with RevenueCat for the most valuable segment (scaling consumer subscription apps) and appears to be winning on experimentation depth and standalone architecture. The free infrastructure tier is a direct competitive attack on RevenueCat's pricing model.

---

## 9. Expansion Path

1. **Win the top of the market:** The top 10 apps on Superwall represent $134M in annual subscription revenue. Winning the next tier of top-grossing consumer apps is the highest-value near-term growth path.

2. **App2Web and web checkout expansion:** As Apple's App Store commission pressure increases and external checkout options expand (driven by DMA enforcement and US antitrust developments), helping apps maximize revenue outside the App Store becomes a significant growth vector.

3. **AI-native developer acquisition:** The MCP server, Claude Code skills, and terminal-based paywall builder are the right product surface for capturing developers building apps with AI coding tools. This is distribution built into the developer workflow, and the volume of new consumer apps being created with AI assistance is increasing rapidly.

4. **Expand retention tooling:** Subscription retention is as important as acquisition. Deepening existing retention features into predictive churn models and automated intervention flows would create additional value capture.

5. **Global expansion:** Superwall's coverage of App Store, Google Play, and Stripe creates a foundation for serving apps that operate across multiple regions and payment systems.

---

## 10. What Is Missing from Public Data

- **RevenueCat comparison:** The specific product and pricing differences between Superwall and RevenueCat from a customer perspective are not fully captured in public materials. Understanding the head-to-head win rate and the primary reasons customers choose one over the other is the most important competitive intelligence gap.
- **Revenue and growth rate:** No disclosed ARR, growth rate, or unit economics. At $1.6B+ in managed annual subscription revenue, the revenue Superwall captures at 1% of paywall-attributed revenue could be meaningful -- but how much of managed revenue flows through Superwall paywalls is unknown.
- **Churn rate among apps:** How long apps stay on the platform and what causes churn is not disclosed.
- **Cal AI concentration risk:** One app at $43.7M ARR is a significant customer concentration risk if Cal AI represents a large share of Superwall's commercial revenue.
- **Agent tooling traction:** How many developers are using the MCP server and Claude Code skills in production, and whether this is generating meaningful new customer acquisition, is unclear.
- **Founder backgrounds:** Brian Anglin and Jake Mor's specific prior experience is not detailed in public sources.

---

## 11. Founder Interview Questions

1. Superwall manages $1.6B+ in annual subscription revenue across 10,000+ apps. What is the paywall-attributed subset of that revenue -- how much are you actually metering at 1% -- and what does that translate to in annual revenue for Superwall?

2. Cal AI runs $43.7M ARR entirely on Superwall. What percentage of your total commercial revenue does Cal AI represent, and what is the plan if they decide to build a custom subscription stack as they scale further?

3. RevenueCat is the dominant competitor. When you win a deal against RevenueCat, what is the specific reason the customer switches -- is it pricing, experimentation capability, the standalone architecture, or something else?

4. The free infrastructure tier is your customer acquisition strategy. What is the conversion rate from free infrastructure user to paywall product customer, and how does that vary by app revenue stage?

5. You have run 4,500+ A/B tests across 100M+ paywall views. What are the two or three most counterintuitive findings from that research -- things that consistently surprise new customers when they start experimenting?

6. The MCP server and Claude Code skills for building paywalls in the terminal are an interesting distribution strategy for AI-native developers. How many developers are using these in production today, and is this generating meaningful new app acquisition for Superwall?

7. App2Web -- external browser checkout from iOS paywalls -- is a significant opportunity given Apple's commission structure. How mature is this feature, what percentage of your apps are using it, and what revenue lift do apps typically see when they turn it on?

8. You offer an automated migration from other subscription platforms. How long does a migration take in practice, how often do migrations surface data integrity issues, and what is the customer experience during the migration window?

9. You have 25 people managing infrastructure for 10,000+ apps. What is the biggest operational or scaling challenge you face -- infrastructure reliability, customer support, API maintenance across Apple and Google platforms, or something else?

10. The business model is 1% of paywall-attributed revenue. As apps scale to $50M-$100M+ ARR and the absolute dollar amount of that 1% becomes very large, do you expect pushback on pricing, and how do you think about the high end of the pricing curve?
