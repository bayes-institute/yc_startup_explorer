# Investment Memo: JustAI (formerly Just Words)

**YC Batch:** W24
**Stage at Analysis:** Pre-seed / seed — very early, team of 4
**Sector:** Agentic marketing automation / AI-powered personalization at scale
**Location:** San Francisco, CA
**Team Size:** 4
**Status:** Active
**Investors:** Y Combinator, Peak XV Partners (formerly Sequoia India)

---

## 1. Industry Reality and Underlying Pain

Enterprise marketing personalization is a widely aspired-to goal and a mostly unrealized one. Every large brand knows that a message tailored to a specific user's behavior, lifecycle stage, and preferences converts better than a generic blast. But the actual state of marketing communications at most companies — even sophisticated ones with modern marketing stacks — is batch-and-blast campaigns with superficial segmentation: a discount email to "users who haven't purchased in 30 days," a re-engagement push to "users who haven't opened in 60 days." Three to five message variants per campaign is considered good practice.

The reason true 1-1 personalization is rare is not a lack of desire — it is a production constraint. Creating 10,000 distinct message variants would require an army of copywriters. Creating 100 variants requires meaningful creative labor. Marketing teams are organized to create campaigns, not individualized communications. The CRM tools they use (Braze, Iterable, Klaviyo) are sophisticated pipeline systems but they rely on humans to create the messages that flow through them.

The consequence is measurable and expensive: industry studies consistently show that personalized messages generate 3-6x higher conversion than generic ones. The delta between what companies send and what they could send represents hundreds of millions in uncaptured revenue at scale, primarily through reduced churn, higher repurchase rates, and reactivation of lapsed users. For a consumer app with 10 million MAUs, even a 0.5% improvement in retention is worth millions of dollars annually.

---

## 2. Why This Problem Deserves a Company Now

Two technical developments have converged to make true 1-1 marketing personalization possible for the first time:

**Generative AI for zero-marginal-cost content production**: LLMs can produce high-quality message variants at effectively zero cost per variant. The limiting factor is no longer writing labor — it is deciding which variant to send to which user. When you can generate 1,000 contextually appropriate message variants in seconds, the production bottleneck disappears entirely.

**Reinforcement learning for adaptive optimization**: Classical A/B testing requires explicit experiment design — a human selects the variants, defines the segments, and waits weeks for statistical significance. RL-based systems can continuously explore the variant space, learn which messages work for which user profiles, and exploit that knowledge — all without explicit experiment setup. The system improves automatically as it sends more messages.

The combination of these two — generative AI for production, RL for optimization — creates an autonomous marketing loop that was conceptually described in marketing technology roadmaps for years but is only now technically achievable with off-the-shelf AI infrastructure. JustAI appears to be building exactly this system.

---

## 3. What Customers Did Before

Before AI-native personalization platforms, enterprise marketing personalization was achieved through:

- **Manual campaign management**: A team of campaign managers designs message variants, selects segments, configures delivery timing, and monitors performance. Typical output: 2-5 campaigns per week, 2-5 variants per campaign, segment-level targeting. This is the dominant model even at sophisticated companies.
- **Predictive segmentation tools**: Tools like Amplitude, Mixpanel, and Segment can predict which users are likely to churn or convert, but they stop at segmentation — a human still creates the content and configures the message delivery.
- **Rules-based personalization**: "If user has not purchased in 30 days AND lifetime value > $100, send variant A." Functional but brittle, requires ongoing maintenance as rules become stale, and cannot adapt to novel user behaviors.
- **In-house ML personalization**: Companies like Pinterest (where co-founder Neha Mittal worked) and Twitter built proprietary ML systems for individual-level personalization. But this requires significant ML engineering investment — a team of 5-10 engineers, months of development, and ongoing maintenance. It is out of reach for all but the largest technology companies.
- **Persado and similar AI language optimization tools**: Tools that use AI to optimize message language within human-authored templates — augmenting human campaign managers rather than replacing the campaign management loop.

The before-state requires either significant human labor (most companies) or significant ML engineering investment (a small number of large tech companies). JustAI is targeting the massive middle — companies large enough to have meaningful personalization opportunity but too small to build Pinterest-scale ML infrastructure.

---

## 4. Product Mechanics

JustAI operates as an "always-on" marketing agent platform with the following apparent architecture:

**User signal ingestion**: The system continuously monitors user behavior signals — app activity, purchase history, content engagement, notification response patterns, session frequency — to build individual-level user profiles.

**AI message generation**: When a personalization trigger fires (user is at risk of churning, user has completed onboarding, user has not engaged in N days), the system generates message content tailored to that specific user's profile and history. The generative layer can produce email copy, push notification text, SMS messages, and in-app messaging.

**RL-based optimization loop**: Rather than running fixed A/B tests, the system uses reinforcement learning to continuously explore which message framing, timing, and channel works for which user profiles. Over time, it builds a policy that is genuinely individualized — different users get fundamentally different message strategies, not just different names in a template.

**"Set-and-forget" automation**: The product is positioned so that once a campaign goal is defined (reduce 30-day churn, increase second purchase conversion), the system operates autonomously — generating, sending, learning, and adapting without requiring human intervention per campaign. This is categorically different from the campaign manager workflow that existing tools support.

**Integration layer**: The system presumably integrates with existing CDPs (Segment, mParticle) and marketing automation tools (Braze, Iterable) as a brain layer on top of the existing infrastructure, rather than requiring customers to replace their existing stack.

---

## 5. Key Wedge and Differentiation

The founder's domain expertise is JustAI's strongest initial wedge. Neha Mittal was Head of Product for Retention and Growth at Pinterest and Twitter — two companies that run some of the most sophisticated user engagement and personalization systems in consumer technology. She is building the product that she could not buy when she was a customer. This is a canonical founder-market fit story: deep understanding of the problem, the buyer's psychology, and the technical requirements.

The technical differentiation is the RL + generative AI combination, which is more sophisticated than the rule-based "AI" features that Braze, Iterable, and Salesforce Marketing Cloud call personalization. The key difference:

- **Braze AI**: Recommends which existing message to send based on predicted user response — the human still creates the message variants.
- **Persado**: Optimizes language at the word and phrase level within human-authored templates — the human still defines the campaign structure.
- **JustAI**: Generates novel messages autonomously and learns which generation strategies work for which users without requiring explicit campaign design per user segment.

The "always-on" positioning is also a meaningful wedge — it reframes the product from a campaign tool to an infrastructure layer, which implies a different (higher) pricing model and a different (stickier) integration depth.

---

## 6. Customer Profile

**Primary buyer**: VP of CRM, VP of Growth, or CMO at a company with a substantial consumer user base — typically a consumer app, e-commerce platform, fintech product, or subscription SaaS business with 500,000+ MAUs where marginal retention improvements translate to significant revenue.

**Secondary buyer**: Enterprise marketing operations leaders at companies with complex customer journeys and multiple touchpoints where personalization opportunity is highest.

**Buyer motivation**: Demonstrable ROI — the product must show measurable lift in retention, conversion, or revenue within a relatively short pilot period. Enterprise marketing buyers are used to evaluating tools on these terms.

**Ideal customer profile signals**: Large user base (personalization opportunity), existing marketing automation stack (JustAI layers on top), data infrastructure (Segment, mParticle, or equivalent), and a retention/engagement problem that current campaigns are not solving.

**Geographic focus**: US-first, given Peak XV Partners (formerly Sequoia India/Southeast Asia) co-led the seed round — possible future international expansion particularly in India and Southeast Asia where the investor has strong portfolio company access.

---

## 7. Business Model and Pricing

Specific pricing was not public in the source data. Based on the product positioning and comparable enterprise marketing tools, the likely structure:

**Platform fee**: Monthly or annual subscription that provides access to the agent infrastructure, integrations, and base message volume.

**Performance component**: A portion of pricing tied to measurable outcomes (incremental revenue, retention lift) would be highly credible given the product's explicit ROI framing. This aligns incentives and makes the ROI case self-evident to buyers.

**Message volume pricing**: Pricing per message sent or per user profile managed is a natural unit for this type of platform — it scales with the customer's business and creates natural expansion revenue.

With a team of 4 and W24 batch, the company is likely in early pilot with 3-10 enterprise customers, still validating pricing and contract structures.

---

## 8. Competitive Landscape

**AI language optimization (closest positioning overlap):**
- **Persado**: AI-powered message language optimization for large enterprises. Has been selling to Fortune 500 brands for a decade with strong results. Competes on the language optimization angle but does not offer autonomous campaign management.
- **Movable Ink**: Dynamic, personalized content rendering at send time. Well-established in email marketing; not an autonomous agent.

**Embedded AI in existing marketing automation:**
- **Braze (Sage AI)**: Predictive segmentation, send-time optimization, and basic AI recommendations — all augmenting the human campaign manager workflow, not replacing it.
- **Iterable**: Similar — AI features that make human campaign managers more effective, not autonomous agents.
- **Salesforce Marketing Cloud Einstein**: Deep enterprise integration but similarly focused on augmenting human-led campaigns.

The structural moat question: the marketing automation incumbents (Braze, Iterable) have massive installed bases and are continuously adding AI features. The risk is that they build "good enough" AI personalization into their platforms over the next 2-3 years. JustAI's response must be either superior performance (demonstrable lift that justifies a separate vendor relationship) or deep specialization that incumbents cannot replicate.

---

## 9. Expansion Path

**Channel expansion**: Starting with email and push notifications, expanding to SMS, WhatsApp, in-app messaging, and eventually paid media (programmatic ad personalization) — each new channel increases the platform's surface area and switching costs.

**Language and international markets**: With Peak XV Partners on the cap table, expansion into India and Southeast Asian markets with localized language generation capabilities is a natural path, particularly for e-commerce and fintech companies in those markets.

**Vertical products**: Specialized versions for e-commerce (cart abandonment, post-purchase sequences, loyalty), subscription SaaS (onboarding optimization, expansion trigger messaging), and fintech (transaction-triggered personalization, financial product upsell) would allow premium pricing and reduce competition from horizontal tools.

**Self-serve tier for growth-stage companies**: Once the enterprise motion is proven and infrastructure is stable, a lower-price self-serve offering for Series A/B companies with smaller user bases could dramatically expand TAM and serve as a top-of-funnel for eventual enterprise upgrades.

**Analytics and attribution layer**: Building a measurement product that helps customers understand the incremental value of personalization (vs. control groups) creates both a retention driver and a proof point for initial sales.

---

## 10. What Is Missing from Public Data

- **Actual performance benchmarks**: What measurable lift (retention improvement, conversion rate increase, revenue per user) are early customers seeing? This is the central question for enterprise buyers and the primary proof of concept.
- **RL cold start details**: How does the system perform with small user populations or limited historical data? RL requires a minimum data volume to outperform simple heuristics — understanding this threshold is critical.
- **Integration architecture**: Whether JustAI truly integrates with Braze/Iterable as a layer on top, or requires customers to route messages through JustAI's own delivery infrastructure, significantly affects the sales process and switching cost structure.
- **Rebranding context**: The transition from "Just Words" to "JustAI" and the original launch ("Scale hyper-personalized messaging with AI") vs. current positioning ("Agentic Marketing Platform") suggests the product has evolved. Understanding what changed — the core technology, the buyer, or just the messaging — is important.
- **ARR and customer count**: With a team of 4 and a 2024 founding, the company is almost certainly pre-revenue or in early pilot. Understanding the pipeline and committed ARR is essential.

---

## 11. Founder Interview Questions

1. What measurable lift — in retention rate, conversion rate, or revenue per user — are your early customers seeing, and over what time period and user base size are you measuring it?

2. How does the RL system handle the cold start problem — at what user volume and message history does the system begin to outperform a well-configured manual campaign, and what does the system do before it reaches that threshold?

3. Does JustAI integrate with existing marketing automation tools (Braze, Iterable) as an intelligence layer on top, or does it require routing messages through your own infrastructure?

4. The product was originally called "Just Words" and positioned around hyper-personalized messaging — what specifically changed as you evolved to "JustAI" and an "Agentic Marketing Platform"? Was this a technical pivot, a buyer pivot, or a messaging change?

5. When an always-on agent is autonomously sending personalized messages to millions of users, how do enterprise customers handle brand safety, compliance reviews, and message approval workflows — is there a human-in-the-loop option?

6. Persado has been selling AI language optimization to Fortune 500 brands for over a decade. Where do you win in a head-to-head comparison with Persado — on performance, autonomy, cost, or something else?

7. What is your current ARR or pipeline committed ARR, and what does a typical early customer contract look like in terms of size and structure?

8. Who is the primary champion in the enterprise sale — the CMO, VP CRM, VP Growth, or marketing ops — and who is the blocker (legal, IT, data privacy)?

9. With a team of 4, how are you managing the technical complexity of RL system development, LLM integration, enterprise CDP/MAP integrations, and customer success simultaneously?

10. What does your vision of success look like in 3 years — a best-in-class point solution for enterprise retention messaging, a full marketing automation platform replacement, or something else?
