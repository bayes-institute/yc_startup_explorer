# Investment Memo: Embrace

**Batch:** YC S19 / YCG F21
**Date of Analysis:** August 2026
**Analyst:** VC Research Team

---

## 1. Company Snapshot

Embrace is a user-focused observability platform built on OpenTelemetry, providing Real User Monitoring (RUM) for mobile and web applications. Founded in 2016 and headquartered in Los Angeles, Embrace serves engineering, SRE, and DevOps teams at companies including The New York Times, Marriott, Warby Parker, Masterclass, Home Depot, and Cameo. The company participated in YC S19 and YC Growth F21, and as of July 2026 is in acquisition discussions with Palo Alto Networks, which announced an intent to extend its observability platform via Embrace's digital experience monitoring technology.

---

## 2. Problem

Engineering teams operating modern web and mobile applications are effectively blind to what their users actually experience. Backend observability tools (Datadog, New Relic, Dynatrace) instrument server infrastructure but have no visibility into the client-side reality: crashes, Application Not Responding (ANR) errors, janky animations, slow network calls on spotty mobile connections, and the full sequence of user actions that preceded a failure. When an issue surfaces in production, reproducing it requires a stack trace without context -- the engineer cannot see what the user tapped, what network conditions they were on, or what preceded the crash. Mobile is particularly complex: thousands of device/OS/version combinations, unpredictable network conditions, and first-party/third-party API entanglement mean that a single deployment can surface radically different behavior across users.

---

## 3. Solution

Embrace captures 100% of user sessions -- not sampled data -- and structures them into high-fidelity timelines that connect user actions to technical events. Core capabilities:

- **Mobile RUM:** Crash reporting with retroactive symbolication, ANR detection starting at 1 second of main thread blockage with flame graph visualization, complete session replay, and network monitoring for all first- and third-party API calls. Supports iOS, Android, React Native, Unity, and Flutter.
- **Web RUM:** Core Web Vitals monitoring with session context, JavaScript error tracking, user journey correlation, and business KPI integration.
- **OpenTelemetry-native architecture:** The only frontend-focused vendor in CNCF. Telemetry flows through OTel, making it composable with any backend observability stack (Chronosphere, Honeycomb, Grafana, Datadog).
- **AI layer:** Natural language filtering in the dashboard, an MCP server that exposes real-user telemetry as a data layer for any AI workflow, and AI-assisted surface of emerging issues before users feel them.
- **SpeedCurve acquisition:** Extended the platform to include synthetic and performance budget monitoring.

---

## 4. Market

The observability market is large and growing. Gartner estimates the Application Performance Monitoring (APM) and observability market at approximately $8-10B and growing at 15-20% annually. Embrace targets the underserved frontend slice: mobile apps process billions of daily sessions, and mobile commerce, gaming, and financial services companies have clear, quantifiable revenue impact from performance degradation. Each percentage point improvement in crash-free session rate or app startup time has measurable conversion and retention impact, making ROI articulation straightforward. The enterprise observability buyer is well-understood, has existing budget, and is actively seeking differentiated tooling as OpenTelemetry displaces proprietary SDKs.

---

## 5. Traction

- Named customers: The New York Times, Marriott, Warby Parker, Masterclass, Home Depot, Cameo -- a diverse, enterprise-grade logo list spanning media, travel, retail, and e-commerce.
- 62-person team, indicating meaningful scale beyond early-stage startup.
- YC Growth round (F21) confirms revenue and growth sufficient to qualify for YC's growth program.
- TechCrunch coverage of a funding round in October 2021 for new mobile data intelligence software.
- SpeedCurve acquisition adds synthetic monitoring capability and web performance intelligence.
- Palo Alto Networks announced (July 21, 2026) an intent to extend its observability platform via Embrace -- the most significant validation signal available.
- MCP Server now generally available, with strong customer feedback on AI workflow integrations.

---

## 6. Business Model

Embrace operates on an enterprise SaaS model. The product targets engineering teams at mid-market and enterprise companies with significant mobile or web traffic. Revenue is likely seat-based or session-volume-based with annual contracts. The OpenTelemetry-native architecture reduces switching costs for customers coming from proprietary SDKs, but it also means Embrace competes on product quality rather than lock-in -- a cleaner long-term position. The Palo Alto Networks relationship may generate distribution revenue or result in a full acquisition.

---

## 7. Team

**Eric Futoran (CEO and Co-Founder):** Previously co-founded Scopely, which became the #1 mobile games publisher (Yahtzee, Walking Dead, Star Trek) -- a rare combination of deep mobile domain expertise and founder-scale outcome experience. Also founded Aggregate Knowledge (first DMP) and was an early employee at Trilogy. This is a repeat founder with demonstrated mobile market understanding.

**Fredric Newberg (Co-Founder):** Engineering co-founder.

A 62-person team at this stage suggests Embrace has achieved meaningful product-market fit and revenue. The CEO's Scopely background is directly relevant -- he built a company that lived and died by mobile app performance, giving him authentic credibility with the customer persona.

---

## 8. Competitive Landscape

- **Datadog / New Relic / Dynatrace:** Backend-first observability. Mobile RUM is a secondary feature. Embrace's 100% session capture and user-first mental model differentiate cleanly.
- **Firebase Crashlytics / Google Analytics:** Free but limited -- crash reporting without session context, no ANR flame graphs, no business KPI correlation.
- **Instabug:** Mobile-focused but narrower feature set, primarily developer feedback and bug reporting.
- **Sentry:** Error monitoring with some session context, but not user-session-first and lacks the mobile depth of Embrace.
- **Dynatrace Real User Monitoring:** Enterprise-grade but proprietary and expensive; OTel compatibility is secondary.

Embrace's competitive position: deepest mobile session intelligence in the market, only OTel-native frontend vendor in CNCF, and now backed by Palo Alto Networks distribution.

---

## 9. Risks

- **Palo Alto Networks outcome uncertainty:** The July 2026 announcement is an intent, not a closed acquisition. If the deal falls through, it could create customer uncertainty.
- **OpenTelemetry commoditization:** As OTel adoption grows, the instrumentation layer may commoditize, putting pressure on Embrace to differentiate at the analytics and insights layer.
- **Backend observability giants expanding:** Datadog and Dynatrace have the resources to build deeper mobile RUM features. Embrace must maintain a multi-year product lead.
- **Sales motion complexity:** Enterprise observability sales involve multiple stakeholders (SRE, DevOps, mobile engineering, VP Engineering) with long sales cycles.
- **Market consolidation:** The observability space is consolidating rapidly.

---

## 10. Investment Thesis

Embrace has earned its position as the definitive user-focused observability platform through a decade of execution in a technically demanding domain. The OpenTelemetry-native architecture was a prescient architectural bet -- now confirmed by the industry's broad adoption of OTel as the standard telemetry wire protocol. The named customer list (NYT, Marriott, Home Depot) demonstrates enterprise revenue at scale. The Palo Alto Networks announcement is the clearest external validation: a $100B+ security and infrastructure company chose Embrace as the user experience intelligence layer for its observability suite, not one of the established backend APM vendors. Eric Futoran's Scopely background gives him authentic domain credibility. At this stage, Embrace is likely at or approaching exit, with the PAN announcement suggesting acquisition is the probable near-term outcome.

---

## 11. Key Metrics to Track

- ARR and ARR growth rate
- Net Revenue Retention (NRR)
- Average session volume monitored per customer
- Mobile vs. web revenue split
- Status and timeline of Palo Alto Networks transaction
- SpeedCurve integration depth and cross-sell rate

---

## 10 Questions for the Founders

1. What is the current ARR and NRR, and how has growth trended since the YCG F21 round?
2. What is the status of the Palo Alto Networks relationship -- intent to acquire, OEM partnership, or distribution agreement?
3. How has the OpenTelemetry-native architecture affected win rates against Datadog's mobile RUM offering in competitive deals?
4. What percentage of revenue comes from mobile RUM versus web RUM, and how is the mix shifting?
5. The MCP Server is now GA -- what are the most common AI workflows customers are building on top of Embrace telemetry, and what is the attach rate?
6. How does Embrace handle enterprises that already have a large investment in a competing APM vendor -- what is the typical land-and-expand motion?
7. What was the strategic rationale for acquiring SpeedCurve, and what synergies have materialized?
8. How are you thinking about the commoditization risk as OTel instrumentation becomes more turnkey?
9. What is the pricing model and average ACV for a mid-market versus enterprise customer?
10. If the Palo Alto Networks transaction closes, what happens to the Embrace brand and product roadmap -- does it operate as an independent unit or get folded into the PAN Cortex platform?
