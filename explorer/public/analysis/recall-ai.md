# Investment Memo: Recall.ai
**The API for Meeting Recording | YC W20 | San Francisco**

---

## 1. Industry Reality and Underlying Pain

The shift to hybrid and remote work has made video conferencing a primary medium through which business gets done. Billions of meeting-minutes occur daily across Zoom, Google Meet, Microsoft Teams, Slack Huddles, Webex, and in-person settings. These meetings generate enormous quantities of unstructured data - conversations, decisions, commitments, insights - that largely evaporate the moment the call ends.

The demand to capture, structure, and act on that meeting data has created an entirely new product category: meeting intelligence. AI-powered note-takers, sales call analysis, interview transcription, compliance recording, coaching tools, and multi-agent meeting participants are all emerging product types that require reliable access to meeting audio, video, transcripts, and participant metadata.

The engineering challenge of building this infrastructure is substantial and frequently underestimated. Each major video conferencing platform has different APIs, authentication models, bot behaviors, and update cadences. Maintaining a meeting bot that reliably joins calls across platforms - handling scheduling changes, network conditions, host admission, waiting rooms, participant audio isolation, and recording quality - requires deep, platform-specific engineering work. Building it independently typically takes 6 or more months of senior engineering time, and maintaining it as platforms update is an ongoing tax.

For a company whose core product is not meeting recording infrastructure but something built on top of it, building and maintaining this infrastructure is pure distraction from their actual product differentiation.

---

## 2. Why This Problem Deserves a Company Now

The meeting intelligence market is in a period of explosive expansion driven by AI. The ability to transcribe, summarize, analyze, and act on meeting content has gone from a research demo to a mature product category in three years, following the commercialization of large language models and high-accuracy speech-to-text models.

This AI wave has created a large and growing population of companies that need reliable meeting recording infrastructure as an input to their AI products. Every AI note-taker, every sales coaching platform, every conversational intelligence tool, every meeting-based AI agent needs the same underlying capability: get the recording, get the transcript, know who said what, know who was there.

The API-first infrastructure model (Stripe for payments, Twilio for SMS, Plaid for banking) is now well-understood and proven in multiple categories. The meeting recording infrastructure layer had no dominant independent provider before Recall.ai. The timing - offering this infrastructure precisely as the AI application layer explodes - is ideal for capturing the market.

Additionally, the form factors are diversifying. The Meeting Bot API (a bot joins the call) is the established pattern, but the Desktop Recording SDK (botless, on-device recording) and Mobile Recording SDK address new contexts - stealth recording, in-person meetings, mobile-first use cases - that expand the addressable surface area substantially.

---

## 3. What Customers Did Before

Before Recall.ai, companies building meeting-intelligence products had three options:

**Build it themselves**: Hire engineers to reverse-engineer each platform's recording capabilities, build and maintain bot infrastructure, handle edge cases across OS versions and network conditions, and rebuild everything every time Zoom or Teams changed their APIs. This consumed 6+ months of engineering time upfront and required ongoing maintenance headcount. Companies like ClickUp, Apollo.io, and Revenue.io faced exactly this choice.

**Use a single-platform vendor**: Some recording APIs existed but were platform-specific (a Zoom-only SDK, a Teams-specific integration). Customers building multi-platform products had to either accept limited coverage or build additional integrations themselves.

**Rely on platform-native exports**: Zoom and Teams offer built-in recording and limited transcript exports. These are inadequate for programmatic use: they lack real-time streaming, accurate speaker identification, participant metadata linking, and the reliability required for production products.

**Accept degraded quality**: Screen-recording-based approaches captured everything on screen including UI buttons, toolbars, and notifications - producing recordings that looked like someone recording their laptop rather than a professional product.

---

## 4. Product Mechanics

Recall.ai offers a unified API across four form factors:

**Meeting Bot API**: A bot joins video conferences as a participant. Can speak, display a recording icon, or send chat messages to satisfy consent requirements; works without any software installed by users; capable of being an active AI participant. Each participant's audio is captured separately, enabling 100% accurate speaker identification even in overlapping-speech scenarios. Output is a clean, professional recording switchable between speaker and gallery view.

**Desktop Recording SDK**: A lightweight SDK integrated into a desktop application. Captures Zoom, Google Meet, Teams, Slack Huddles, and in-person meetings without a bot appearing in the call. No visible bot, lower cost than the bot API (runs on the user's machine), captures in-person audio. The SDK automatically detects when a meeting starts even if unplanned. Integration requires approximately 10 lines of code.

**Calendar Integration API**: Free-to-use API that connects to Google Calendar and Microsoft Outlook. Provides participant emails, meeting titles, meeting transcripts, and recording metadata, all synchronized to calendar events. Handles edge cases like schedule changes, multi-meeting calendar blocks, duplicate bot prevention within an organization, and custom rules for which meetings to record.

**Mobile Recording SDK**: Targets in-person meetings, cell phone calls, and VOIP calls - extending capture to contexts not covered by the video conferencing bot model.

Infrastructure characteristics: 99.9% SLA, 24-hour integration to production, prorated billing to the second, real-time data streaming.

---

## 5. Key Wedge and Differentiation

**Reliability as the core differentiator**: Recall.ai's primary claim is that it has higher reliability than competitors. In production environments where a missed recording or transcript failure directly degrades an end-user experience, reliability is not a feature - it is the product. Recall.ai's 99.9% SLA is a hard commitment that competitors have not historically matched.

**Speaker identification accuracy**: The audio architecture that captures each participant's audio separately enables speaker identification that remains accurate even when multiple people talk simultaneously. This is a meaningful technical advantage for transcript-dependent AI applications.

**Form factor breadth**: By offering both bot-based and botless (Desktop SDK, Mobile SDK) recording, Recall.ai covers use cases that are inaccessible to bot-only providers. Meeting notetaking apps that want a stealthier experience, field sales tools that need mobile recording, and in-person meeting capture are all served without requiring a separate infrastructure vendor.

**API-first architecture**: Integration in 24 hours and 10 lines of code for the Desktop SDK are unusually low friction for enterprise infrastructure. This enables rapid onboarding of developer customers and a product-led growth motion that is rare in infrastructure.

**Network moat**: With 3,000+ companies using the API, Recall.ai has effectively become the default meeting recording infrastructure provider. This creates a reference base that is self-reinforcing - new companies building meeting products are increasingly likely to encounter Recall.ai in the stacks of companies they study.

---

## 6. Customer Profile

**Primary customer**: Software companies building AI-powered products that require meeting data - note-takers, sales intelligence platforms, conversational AI tools, HR/interview platforms, compliance and legal recording tools, customer success platforms, and meeting-based AI agents.

**Named customers**:
- **ClickUp**: Major project management platform. Use of Recall.ai suggests ClickUp has built meeting recording features on top of Recall.ai's infrastructure rather than building it in-house.
- **Apollo.io**: Prominent B2B sales intelligence platform with hundreds of thousands of users. Meeting recording is likely core to call recording and coaching features.
- **Revenue.io**: Revenue intelligence and conversation analytics platform. Meeting data is the primary raw material for their product.

**Customer scale indicator**: 3,000+ companies using the API, processing millions of hours of meeting data. This is a large, diverse developer base - a strong indicator of product-market fit and category leadership.

**Secondary use case emerging**: AI agents that actively participate in meetings (Output Media API) extends the customer profile from passive recording tools to active meeting AI participants.

---

## 7. Business Model and Pricing

**Usage-based model** priced per hour of recording:

- **Pay As You Go**: First 5 hours free, then $0.50/hour. No commitment.
- **Launch plan**: For companies launching products. Custom terms not publicly disclosed; presumably volume discounts over PAYG.
- **Enterprise**: White-glove security, support, and infrastructure. Custom pricing.
- **Startup program**: Introductory rate of $0.25/hour for the first 10,000 hours for early-stage startups.

**Unit economics characteristics**:
- No participant-count multiplier - billing is purely on recording duration.
- Prorated to the second, creating trust with developer customers.
- The Meeting Bot API runs in cloud VMs (higher cost); the Desktop Recording SDK runs on user devices (lower cost, since infrastructure cost is externalized).
- Volume discounts imply tiered pricing at scale.

**Revenue math**: If even 20% of the 3,000+ customers are processing 1,000+ hours per month at blended rates of $0.30/hour (accounting for enterprise discounts), that implies $72M+ ARR at scale. Actual figures are unknown but the revenue model has strong leverage.

**Expansion driver**: As AI applications grow their user bases and meeting volumes increase, Recall.ai's revenue grows proportionally without additional sales effort. Volume-based revenue in a growing category has exceptional LTV characteristics.

---

## 8. Competitive Landscape

**Daily.co**: Video infrastructure API including recording capabilities. Primarily a video platform company rather than a recording-first infrastructure provider. Lower brand recognition in the meeting recording API market.

**Fireflies.ai, Otter.ai, Grain**: Consumer/SMB meeting recording products that have also opened APIs. Their primary business is end-user products, not infrastructure; their API offerings are secondary and potentially competing with their own products.

**Symbl.ai**: Conversation intelligence API. More focused on NLP and analysis layers than reliable recording infrastructure across platforms.

**Platform-native APIs**: Zoom, Teams, and Google all offer recording and transcript APIs directly. These are platform-specific, often require users to be on paid plans, and lack the cross-platform unification and advanced features (speaker isolation, participant metadata, real-time streaming) that Recall.ai provides.

**Custom-built**: The build-it-yourself option remains available. For companies with deep engineering resources and a platform-specific use case, building in-house may be rational. Recall.ai competes by making the build option visibly expensive and risky.

Recall.ai's position as the dominant independent API for meeting recording across all major platforms, with 3,000+ customers and two funding rounds, creates a defensible market position.

---

## 9. Expansion Path

**Active meeting AI agents**: The Output Media API opens an entirely new product category. As AI meeting participants become mainstream - AI that actively participates, answers questions, takes actions during calls - Recall.ai becomes the infrastructure layer not just for passive recording but for active AI presence in meetings. This is a substantially larger market.

**Mobile SDK expansion**: In-person meetings, phone calls, and mobile-first workflows represent a large unaddressed surface area. Penetrating mobile recording use cases extends the platform into customer-facing conversations, fieldwork, and emerging markets.

**Analytics and enrichment**: With millions of hours of meeting data flowing through the platform, Recall.ai could offer aggregated analytics (meeting patterns, talk ratios, topic frequency) or enrichment services (transcript confidence, topic tagging) as value-added API features with higher margin.

**International meeting platforms**: Zoom, Teams, and Google dominate North America and Western Europe, but regional platforms dominate other markets. Expanding platform coverage unlocks international markets.

**Enterprise security and compliance**: Regulated industries (financial services, healthcare, legal) have specific requirements around call recording compliance, data residency, and retention. A Recall.ai product specifically designed for compliance recording could unlock significantly higher ACVs.

---

## 10. What Is Missing from Public Data

- **Series B size and valuation**: The September 2025 Series B is announced but the round size and post-money valuation are not public. This is the key signal of institutional confidence at this stage.
- **ARR and growth rate**: No revenue figures disclosed. Given the usage-based model, revenue is highly computable from meeting hours processed but actual numbers are private.
- **Gross margin**: The infrastructure cost of running Meeting Bot VMs at scale is a meaningful variable. The mix between bot API (higher cost) and Desktop SDK (lower cost) determines blended margins.
- **Competitive win/loss data**: With 3,000+ customers, what is the current distribution by use case and vertical? Are there concentration risks in specific segments?
- **Churn characteristics**: Do customers churn as their own products succeed or fail, creating revenue instability tied to the fortunes of startups?
- **Platform risk**: The three major video platforms could theoretically restrict bot access or offer native competing APIs.
- **Batch year discrepancy**: The YAML lists batch as W20 but year founded as 2022. Clarification on the actual founding timeline would help understand the founding story.

---

## 11. Founder Interview Questions

1. The YAML shows W20 batch but 2022 as the founding year - can you walk through the actual company timeline from initial idea through YC to where you are now? What problem were you originally solving before landing on meeting recording infrastructure?

2. Platform risk is the most cited concern for meeting bot companies - Zoom, Google, and Microsoft all have the capability to restrict bot access or offer native competing APIs. How have platform dynamics evolved since you launched, and what is your actual assessment of this risk today?

3. You claim to be the most stable provider and have published reliability comparisons against competitors. What is your actual measured uptime across platforms, and which platform causes the most reliability challenges?

4. With 3,000+ customers, what does the revenue concentration look like? Do your top 10 customers represent more than 50% of revenue, and what is your NRR from the customer base as a whole?

5. The Output Media API allows AI agents to speak during meetings. How significant is the inbound demand for that capability, and do you see it eventually exceeding the passive recording use case in revenue terms?

6. The Desktop Recording SDK runs on the user's device, substantially reducing your infrastructure costs compared to the Meeting Bot API. What percentage of new customers are choosing the Desktop SDK versus the bot, and how is that mix trending?

7. What is your gross margin today, and how does it differ between the Meeting Bot API (cloud VM cost) and the Desktop Recording SDK (compute externalized)?

8. How are you thinking about the regulated enterprise market - financial services, healthcare, legal - where compliance recording requirements create significantly higher willingness to pay?

9. AI meeting agents that actively participate in calls seem like a large and potentially competitive market. Are your API customers building these agents on top of Recall.ai, and do you see yourself potentially building an end-user product in this space?

10. If you were building Recall.ai again from scratch today, what would you do differently in terms of architecture, go-to-market, or pricing?
