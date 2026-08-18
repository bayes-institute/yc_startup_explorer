# 1stCollab — VC Analyst Investment Memo

**YC Batch:** W23  
**Headquarters:** San Francisco, CA  
**Category:** MarTech / Influencer Marketing Automation / Creator Economy  
**Team:** 11 employees  
**Founded:** 2022  
**Website:** https://1stcollab.com  
**Data Confidence:** Medium — website crawled but content was minimal (stealth mode or JS-heavy); YC description and founder bios are detailed

---

## The Industry Reality and Underlying Pain

Influencer marketing is a $21 billion global industry in 2024, growing at approximately 15-20% annually. It has become a primary customer acquisition channel for DTC brands, consumer apps, and increasingly B2B software companies. Yet the operational infrastructure for running influencer campaigns is embarrassingly primitive compared to every other digital marketing channel.

Consider the contrast: a brand can set up a Facebook or Google ad campaign in an hour — audience targeting, creative upload, bid setting, conversion tracking — and have it running automatically at scale, with real-time analytics on every dollar spent and every conversion driven. The entire workflow is software-native.

Now consider what a brand must do to run an influencer marketing campaign. Step one: manually search Instagram, TikTok, or YouTube to find relevant creators — scrolling through thousands of profiles, checking follower counts, engagement rates, and content quality by eye. Step two: reach out via DM or email (often ghosted). Step three: negotiate a rate with no standard pricing, no market transparency, no benchmark. Step four: draft a contract from scratch, because influencer deals have no standard legal template. Step five: wait for content, review it, approve it, track whether it posted on time. Step six: manage payment — often via PayPal or Venmo for small creators, wire for international ones, with no systematic tracking. Step seven: collect W-9 or W-8BEN tax documentation for US tax reporting (1099s required for payments over $600). Step eight: measure whether any of it actually drove sales, usually by comparing promo code redemptions in a spreadsheet.

For a brand running 10 influencers, this is a part-time job. For a brand running 100 influencers simultaneously — which is the scale at which influencer marketing actually delivers meaningful CAC advantages over paid social — it becomes a team of 3-5 people spending most of their time on logistics rather than strategy.

The existing solutions are inadequate. Working with an influencer marketing agency costs 15-25% of campaign spend and adds multiple layers of communication delay. Existing platforms (Grin, AspireIQ, Klear) offer contact management and basic workflow tools but do not automate negotiation, handle payments and taxes, or close the loop to actual conversion attribution. They are CRMs for influencer relationships, not automation systems.

1stCollab's claim is direct: "the world's only full-automated, performance-optimized influencer marketplace." That is an audacious claim that deserves careful examination.

---

## Why Now

Two forces converged to make this product possible in 2022-2023 that were not available before.

First, AI/LLM capability. The negotiation automation, smart recommendation, and performance prediction features of an influencer marketing platform require AI sophistication that was not reliably available before GPT-4 class models. Automating a negotiation with a human creator — proposing rates, responding to counteroffers, adjusting deliverables — requires conversational AI that can adapt to context. This is now possible.

Second, the creator economy infrastructure has matured. Payment rails (Stripe, Wise for international), e-signing (DocuSign), tax document collection, and attribution tracking (UTM parameters, first-party pixels, conversion APIs) are all mature and API-accessible. The integration work to connect these into a single workflow is now tractable for a small engineering team.

The market timing is also right because the influencer marketing industry has outgrown its informal origins. In 2015, influencer marketing was primarily a brand awareness play managed by PR agencies. By 2022, it was a performance marketing channel expected to generate measurable ROI alongside paid social. Brands now want to know exactly which creator drove which sale — and the manual spreadsheet approach cannot provide that at scale.

---

## Founding Team: The Pinterest Pedigree

All three co-founders worked at Pinterest in senior product and engineering roles. This is not incidental — it is the direct reason they are qualified to build this:

**Leon Lin (CEO):** Head of Discovery at Pinterest, responsible for the Home Feed, Search, and Pins teams. He built the recommendation algorithms that determine what content Pinterest shows to 400+ million monthly users — the exact technology needed to match brands with relevant creators and predict which creator content will resonate with which audience. He spent 9+ years at Pinterest as the company scaled from 100 to 3,000 employees.

**Varun Bansal:** Product Manager at Pinterest across the homefeed recommendations team, international growth, and creator engagement and community teams. He understands both the algorithmic side of content recommendation and the human side of what motivates creators — critical knowledge for building a two-sided marketplace.

**Andrew Liu:** Tech Lead on search and recommendations at Pinterest and Coupang. He built the engineering systems behind Pinterest's discovery infrastructure.

Three people who spent years inside one of the world's largest visual content discovery platforms, building recommendation systems that match content with audiences at scale, left to build a platform that does the same for brands and creators. The domain fit is almost perfectly calibrated.

---

## Product Mechanics

1stCollab automates the complete influencer campaign lifecycle:

**Discovery and recommendations:** AI-powered search of a creator database, filtered by audience demographics, engagement quality, content category, and past performance metrics. The "smart recommendations" feature identifies creators who are likely to perform well for a specific brand based on historical campaign data.

**Automated outreach:** The platform handles initial outreach to creators on the brand's behalf — personalized messages at scale, without requiring the brand to send individual DMs.

**Negotiation automation:** When a creator responds, 1stCollab's AI handles the back-and-forth negotiation — proposing rates, responding to counteroffers, and reaching agreement on deliverables and timelines without human intervention from the brand team.

**Contracts:** Automated contract generation and e-signature collection. Standard influencer contract templates with customizable terms.

**Payments and tax:** Automated creator payments via the platform, with automatic W-9 collection, 1099 issuance, and international payment support. This is often cited by brands as one of the biggest operational pain points — getting a handle on tax compliance for hundreds of creators across different countries.

**Performance tracking:** Real-time conversion and revenue attribution. The platform tracks which creator drove which sale through tracking links, promo codes, and conversion pixel integration. A/B testing capability allows brands to test different creator types, content formats, or audiences systematically.

The stated outcome: a brand can launch an influencer marketing campaign in less than 30 minutes. The comparison to traditional approaches (days or weeks) is the value proposition.

**Known results:** The YC description claims they have "saved [brands] over $1M annually in influencer spend." This framing implies two things: operational cost savings (less time spent on manual work) and campaign ROI improvement (spending influencer budget on better-performing creators).

---

## Key Wedge: Performance Attribution Closes the Loop

The single most important differentiation in the influencer marketing platform space is not discovery or contract management — it is attribution. The ability to tell a brand exactly which creator drove which purchase, at what cost per acquisition, transforms influencer marketing from a brand awareness channel (subjective, hard to justify) into a performance marketing channel (measurable, comparable to CPM and CPA benchmarks from paid social).

For a DTC brand whose CMO has to justify every marketing dollar to a CFO, this is the difference between influencer marketing being a discretionary experiment and a scaled, ongoing channel. When influencer spend has the same measurement rigor as Google and Facebook ads, it competes on equal footing for budget allocation.

1stCollab's combination of tracking links, promo codes, and conversion pixel integration — the attribution infrastructure — is what enables this performance measurement. Most competing platforms offer some version of UTM-based tracking but do not close the loop to actual revenue attribution with the depth that performance marketers demand.

The Pinterest founders' background in recommendation and ranking algorithms also gives them a genuine technical advantage in the performance optimization piece: they know how to train models on engagement and conversion data to predict which creator-brand combinations are likely to perform, using the same mathematical frameworks they applied at Pinterest.

---

## Customer Profile

**Buyer:** VP of Marketing, Growth Marketing Manager, or Head of Influencer Marketing at a DTC or consumer brand.

**User:** The marketing coordinator or influencer marketing specialist who manages day-to-day campaign operations.

**Primary customer segment:** DTC brands at Series A-C stage — companies with $5-50M in annual revenue, an established product-market fit, and marketing budgets large enough to run meaningful influencer programs (>$30K/month in creator spend) but not so large that they have an in-house influencer team.

**Secondary customer:** Larger, established brands looking to scale influencer programs beyond what their existing team can manage manually. 1stCollab claims to have helped brands "scale to thousands of influencers" — suggesting the platform is capable of managing programs at significant creator volume.

---

## Business Model and Pricing

Pricing is not publicly listed on the website. Based on the market category and company stage, the most likely structure is:

**Monthly SaaS subscription:** Tiered by number of active creators managed, monthly campaign spend processed, or number of campaigns running simultaneously. Given the 11-person team and W23 vintage, the company is likely in the $500K-$3M ARR range (inference, not confirmed).

**Potential take-rate:** Some influencer platforms charge a percentage of creator payments processed through the platform, in addition to or instead of a subscription fee. This creates aligned incentives but limits adoption for high-volume, high-spend programs.

**Enterprise tier:** For larger brands managing 500+ creators, a custom contract with dedicated support, advanced analytics, and custom integrations.

---

## Competitive Landscape

| Competitor | Primary Market | Key Gap vs. 1stCollab |
|---|---|---|
| Grin | Mid-market/enterprise brands | Good workflow tool; weak performance attribution; no full automation |
| Aspire (AspireIQ) | Mid-market brands | Similar scope; less AI automation; no negotiation automation |
| CreatorIQ | Enterprise brands | Enterprise-focused; expensive; complex; no SMB focus |
| Klear (Meltwater) | Large brands/agencies | Analytics focus; not a campaign automation platform |
| Impact.com | Performance affiliate/influencer | More complex; affiliate-primary; not influencer-native |
| LTK (LikeToKnowIt) | Fashion/lifestyle influencers | Creator-centric marketplace; narrow vertical |

The competitive positioning is in the "full-stack automation" claim. Most platforms do some pieces of the workflow. 1stCollab claims to do all of it, with performance optimization at the center. No competitor has clearly won this positioning yet.

---

## Expansion Path

**Vertical expansion:** Started in DTC fashion, beauty, and consumer goods; expanding to consumer tech, gaming, food and beverage, and eventually B2B software (LinkedIn influencers, thought leadership campaigns).

**Geographic expansion:** Influencer marketing is global. European and Asian markets have similar operational pain points, with additional complexity from multi-currency payments, different social platforms (Xiaohongshu in China, Kakao in Korea), and different tax jurisdictions.

**Creator-side products:** As the platform grows, creators themselves become a product surface. Creator dashboards, performance analytics, brand-matching tools, and payment management features for the creator side create a supply-side network effect.

**Managed services:** For brands that want to outsource influencer programs entirely, a managed service layer where 1stCollab's team runs campaigns is a natural high-margin upsell.

---

## What Is Missing from Public Data

- Pricing not published
- Customer count and ARR not disclosed
- The website was minimal/stealth at crawl time — no case studies, no customer logos, no detailed product screenshots available
- Attribution methodology not technically detailed
- Team composition beyond the three founders not described
- Churn rate and customer expansion dynamics not disclosed
- Whether the "negotiation automation" is fully AI-driven or involves human 1stCollab team members

---

## Founder Interview Questions

1. The full automation claim — including negotiation automation — is the boldest part of your pitch. What percentage of campaign setups complete without any human intervention from either the brand or 1stCollab, and what are the edge cases that still require manual input?

2. Performance attribution is the key differentiation. Walk me through exactly how you attribute a sale to a specific creator when the customer journey might include seeing the creator post, then a retargeting ad, then a Google search — how do you handle multi-touch?

3. You came from Pinterest, which runs some of the world's most sophisticated content recommendation algorithms. To what degree is the creator recommendation engine at 1stCollab actually leveraging that expertise, vs. being a simpler matching tool?

4. Of the hundreds of startups that launched their first campaign with you, what percentage became ongoing recurring customers with growing programs? And what caused the ones who churned to leave?

5. The $1M+ in annual influencer spend savings claim — is that operational savings (time and labor costs), or is it performance improvement (same budget driving more sales because better creators are selected)?

6. What does the sales cycle look like for a new brand? Who initiates contact, what is the typical time from demo to signed contract, and what is the average ACV?

7. The negotiation automation feature is interesting and unusual — no platform competitor has clearly done this. How does the AI handle a creator who negotiates non-standard terms, asks unusual questions, or requests a counter-proposal that breaks your template structure?

8. You have 11 employees. Gustaf Alstromer (former Head of Growth at Airbnb, now YC partner) is your group partner. What growth levers have you identified that let you scale to $10M+ ARR without needing to dramatically increase headcount?

9. What is the competitive dynamic with agencies? Do influencer marketing agencies see 1stCollab as competition (you disintermediate them) or as a tool (you make them more efficient)? And do agencies use the platform or avoid it?

10. Creator relationships are fundamentally human. A creator who has worked with 1stCollab brands trusts the platform. How are you building that creator-side trust and loyalty in a way that creates network effects?
