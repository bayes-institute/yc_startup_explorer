# Investment Memo: Sendbird

**Batch:** YC W16 | **Status:** Active | **Stage:** Growth / Late-Stage | **Location:** San Francisco, CA

---

## 1. Executive Summary

Sendbird is a mature, enterprise-grade communications infrastructure and AI customer experience platform founded in 2013 (YC W16). The company powers 300M+ monthly active users across customers including DoorDash, Match Group, Yahoo!, PayPal, and Walgreens, and has raised 220M+ from top-tier investors including ICONIQ, Tiger Global, SoftBank Vision Fund, Meritech, and Emergence Capital. Sendbird is in active transition from a communications API business to an AI agent platform (branded delight.ai), repositioning itself as the AI-native customer experience infrastructure layer for enterprise. At 300 employees and unicorn-level valuation (1B+ at its 2021 Series C), Sendbird is one of YC most successful companies and is now executing a strategic pivot to capture AI-era customer experience spend.

---

## 2. Company Overview

| Field | Detail |
|---|---|
| Founded | 2013 |
| YC Batch | W16 |
| Team Size | 300 |
| Total Raised | 220M+ |
| Last Disclosed Valuation | 1B+ (April 2021 Series C) |
| Lead Investors | ICONIQ, Tiger Global, SoftBank Vision Fund, Meritech, Emergence, Shasta |
| Website | sendbird.com |
| MAU | 300M+ |
| Key Customers | DoorDash, Match Group, Yahoo!, PayPal, Walgreens |

Sendbird operates two distinct but converging product lines: (1) the Sendbird Communications API -- chat, video, and live streaming infrastructure for mobile apps; and (2) the AI customer experience platform (delight.ai) -- an AI concierge providing hyper-personalized customer experiences across the full customer journey.

---

## 3. Problem

Enterprise businesses face a dual crisis in customer experience:

- **Cost escalation in customer support:** Human-operated contact centers are expensive, inconsistent, and difficult to scale. Customer support is often the largest operational cost center for consumer-facing businesses.
- **Generic AI chatbot failure:** First-generation AI chatbots have earned customer hostility through robotic interactions, failure to resolve issues, and poor integration with transactional systems. Customer satisfaction with AI support channels remains low.
- **Fragmented communications infrastructure:** Building chat, in-app messaging, live streaming, and push notifications from scratch requires significant engineering investment and ongoing maintenance. Most product teams would rather purchase this infrastructure.
- **Data and personalization gap:** Businesses have rich customer data (transaction history, preferences, support history) but no way to deploy it in real-time across customer interactions in a personalized, context-aware manner.
- **Agent-to-agent coordination:** As AI agents proliferate across enterprise operations, the infrastructure for agent orchestration and communication between AI systems becomes a new infrastructure requirement.

---

## 4. Solution

**Sendbird Communications API (core infrastructure product):**
- Chat, messaging, video, and live streaming APIs for mobile and web applications.
- Handles message delivery, user authentication, moderation, content storage, and push notifications at scale (billions of messages/month).
- SDKs for iOS, Android, React Native, Flutter, Unity, and web.
- Powers in-app messaging for marketplaces (DoorDash driver-rider chat), dating (Match Group), payments (PayPal customer support), and health (Walgreens pharmacy chat).

**delight.ai (AI customer experience platform):**
- AI concierge that provides hyper-personalized customer experiences across the entire customer journey (pre-sale, in-purchase, post-purchase, support).
- Built on the existing 300M+ MAU infrastructure, with access to rich interaction history for personalization.
- A2A (Agent-to-Agent) vision: Infrastructure for AI agents that connect businesses and individuals, enabling inter-agent coordination at scale.

---

## 5. Market Opportunity

Sendbird operates across multiple large and converging markets:

- **Communications API (CPaaS) market:** Global CPaaS market projected at 45B by 2027. Sendbird competes in the in-app messaging sub-segment with structural advantages from its existing customer base and infrastructure.
- **AI customer experience / AI agents:** Gartner projects that by 2027, 50% of all customer interactions will be handled by AI. The AI customer experience platform market is projected to exceed 25B by 2028.
- **Enterprise contact center AI:** The global contact center AI market is projected to reach 7.5B by 2027.
- **Agent-to-Agent infrastructure:** As enterprise AI deployments proliferate, the infrastructure layer for agent orchestration becomes a new 10B+ market category that Sendbird is uniquely positioned to occupy given its existing messaging infrastructure.

The strategic logic of Sendbird pivot is sound: a company that already handles 300M+ conversations per month has the data, infrastructure, and customer relationships to become the AI layer on top of those conversations.

---

## 6. Business Model

Sendbird business model has evolved across two phases:

**Phase 1 (Communications API):**
- Usage-based pricing on messages delivered, MAU, and storage.
- Enterprise contracts with large consumer apps, typically 100K-1M+ ARR.
- High retention driven by deep technical integration into customer products.

**Phase 2 (AI Platform / delight.ai):**
- Likely platform subscription plus usage-based AI interaction pricing.
- Land in existing communications API customers and expand into AI agent capabilities.
- Net revenue expansion opportunity: AI capabilities command higher price points than raw messaging infrastructure.

The existing customer base (300M+ MAU across enterprise logos) is a critical advantage for the AI pivot -- Sendbird can sell delight.ai into contracts where it already has technical integration, security review completed, and executive relationships established.

---

## 7. Traction

- **Scale:** 300M+ MAU across the platform -- one of the largest conversation infrastructure deployments in the world.
- **Enterprise customer quality:** DoorDash, PayPal, Walgreens, Yahoo!, Match Group represent a cross-industry portfolio of household-name enterprise customers, each with multi-year integration depth.
- **Funding trajectory:** 220M+ raised across multiple rounds with top-tier investors signals sustained investor confidence through multiple market cycles.
- **Unicorn status:** 1B+ valuation at April 2021 Series C (100M round) -- at the time, a validation of the communications API market leadership.
- **CEO personal brand:** John S. Kim background as Korea all-time Unreal Tournament champion and Paprika Lab founder (acquired social gaming company) adds an unusual founder dimension that attracts press and developer community attention.
- **AI product launch:** The active development of delight.ai and the explicit pivot to AI customer experience is a strategic repositioning consistent with where enterprise software spend is shifting.

---

## 8. Team

**John S. Kim (Co-Founder and CEO):** Former competitive gamer (Korea all-time Unreal Tournament champion), serial entrepreneur (founded and sold Paprika Lab, a social gaming company), and now building one of the world largest conversation platforms. Kim technical depth (CS engineer background) combined with consumer product instincts (gaming, social apps) is well-suited for a platform that powers consumer-facing experiences.

**Harry Kim (Co-Founder and CTO):** Engineering background with focus on the technical infrastructure underpinning Sendbird scale. Sustaining 300M+ MAU at high reliability and low latency requires significant infrastructure expertise.

**Brandon Jeon (Co-Founder, Head of Trust and Safety):** Focused on developer experience and quality engineering -- a critical function for a developer-first API platform where trust is the primary purchase criterion.

**Assessment:** The founding team has grown the company from YC W16 to 300 employees and unicorn valuation over a decade, demonstrating sustained execution through multiple market cycles. The key question is whether the team can execute a platform pivot as effectively as they built the original communications API business.

---

## 9. Competitive Landscape

**Communications API (legacy core):**

| Competitor | Positioning | Sendbird Position |
|---|---|---|
| Twilio | Broader CPaaS (SMS, voice, email) | Sendbird more in-app messaging-specific |
| Stream | Chat API for apps | Direct competitor; Sendbird larger scale |
| TalkJS | Chat API for marketplaces | Sendbird broader feature set |
| PubNub | Real-time messaging infrastructure | Sendbird more feature-complete for consumer apps |

**AI Customer Experience (growth bet):**

| Competitor | Positioning | Sendbird Position |
|---|---|---|
| Intercom | AI-first customer support | Sendbird has deeper in-app integration; larger MAU |
| Zendesk AI | Support platform with AI layer | Enterprise incumbent; Sendbird more API-native |
| Salesforce Einstein | CRM-native AI | Different buyer; Sendbird more product-embedded |
| Sierra AI | AI customer service agents | Pure-play AI; Sendbird has infrastructure advantage |
| Ada | AI customer service | Sendbird has existing customer relationships |

The AI customer experience market is intensely competitive. Sendbird primary advantage is the existing 300M+ MAU infrastructure, which provides data, integration depth, and customer access that pure-play AI competitors lack.

---

## 10. Risks

1. **Pivot execution risk:** Transitioning from a developer-led API business to an enterprise AI platform is a significant organizational and go-to-market change. Many successful API companies have struggled with this evolution.
2. **Valuation reset:** Sendbird 1B+ valuation was set in April 2021 at the peak of the growth software multiple environment. The current market values SaaS companies at significantly lower multiples; a flat or down round would create internal dynamics challenges with existing investors and employees.
3. **AI competition intensity:** The AI customer experience market is one of the most competitive segments in enterprise software. Well-capitalized competitors (Salesforce, Zendesk, Intercom, plus well-funded AI-native startups) are racing to the same buyers.
4. **Communications API commoditization:** The core CPaaS/in-app messaging market is increasingly commoditized, with price pressure from competitors and open-source alternatives. Without the AI pivot, the core business faces margin compression.
5. **Customer concentration:** Large enterprise customers (DoorDash, PayPal, etc.) represent significant ARR concentration. Loss of a major account would be material.
6. **Team scale challenges:** At 300 employees, organizational complexity is significant. Maintaining product velocity and technical culture during a strategic pivot is difficult at this scale.

---

## 11. Investment Thesis

Sendbird is at a critical strategic inflection point. The company has built genuine scale (300M+ MAU, 220M+ raised, blue-chip enterprise customers) on the back of communications API infrastructure, and is now executing a pivot to become the AI customer experience platform of record for those same enterprises. The strategic logic is sound: Sendbird already has the trust, technical integration, and customer relationships that AI-native competitors must build from scratch. The risk is whether the company can execute the platform pivot without losing its developer-community roots, and whether the delight.ai product can differentiate in an intensely competitive AI customer experience market. For a late-stage investor, this is a bet on execution of a well-reasoned strategic pivot by a proven founding team at a company with legitimate scale. The 2021 valuation creates a potential entry point challenge -- the question for secondary or growth investors is whether the current market price reflects the AI pivot opportunity or the risk of it.

**Verdict: Strategic interest as a late-stage or secondary investment; recommend detailed revenue analysis, AI product traction metrics, and assessment of delight.ai differentiation versus Intercom/Sierra AI.**

---

## 10 Questions for the Founders

1. What is Sendbird current ARR and growth rate -- specifically, how has the core communications API ARR trended over the past 24 months as the AI pivot has advanced? Is the core business growing, flat, or declining?
2. How much of current ARR comes from delight.ai / the AI customer experience platform versus the legacy communications API? What is the NRR for each product line?
3. The 1B+ valuation was set in April 2021. What is the current implied valuation based on recent secondary transactions or internal modeling, and how does the board think about the path to a liquidity event (IPO, strategic acquisition, or further private growth)?
4. Intercom and Zendesk AI are moving aggressively into AI-native customer experience. What is the primary reason a DoorDash or PayPal would expand from Sendbird communications API to delight.ai instead of moving to Intercom AI platform, given Intercom established support workflow context?
5. The A2A (Agent-to-Agent) vision is ambitious -- what does this look like in practice today? Are there live deployments of A2A coordination using Sendbird infrastructure, and which customer segment is showing the most demand for this capability?
6. How do you think about the build-versus-buy dynamic in AI customer experience? Large enterprises (PayPal, DoorDash) have significant AI teams that could build internal solutions -- what is your evidence that they will buy from Sendbird rather than build?
7. The communications API market is increasingly commoditized. What prevents a customer from replacing Sendbird messaging infrastructure with open-source alternatives or cheaper competitors, now that the AI agent layer is the primary value proposition?
8. At 300 employees, what does the organizational structure look like across communications API versus delight.ai? How are resources being allocated, and is there internal tension between maintaining the core API business and investing in the AI platform?
9. What is the profile of a delight.ai customer -- is it the same buyer (product/engineering) as the communications API customer, or is it a new buyer (CX/CX operations/Chief Customer Officer)? How does this affect sales motion and sales cycle length?
10. Given 220M+ in total funding, what does the current cash position look like, and what is the runway horizon? Is a Series D anticipated, and if so, what are the target metrics for that raise?
