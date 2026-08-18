# A1Zap by A1Base — VC Analyst Investment Memo

**YC Batch:** W25 | **Location:** San Francisco, CA | **Category:** Social / Consumer
**Team:** 2 co-founders (Pasha Rayan, Pennie Huang) | **Founded:** 2025 | **Website:** https://www.a1zap.com
**Data Confidence:** Medium — website is substantive and detailed; no revenue data, user counts, or fundraising details beyond YC backing

---

## Industry Reality and Underlying Pain

The landscape of social media in 2025 is characterized by a profound bifurcation: massive, algorithmically-driven platforms that optimize for passive consumption, and a long tail of group chats, shared spreadsheets, and informal tools that serve local community needs without any real infrastructure. On university campuses specifically, this gap is acute. Students constantly create ad hoc coordination mechanisms — Google Sheets for apartment cost transparency, group chats for blocking group matching, Instagram polls for club elections — but these tools are ephemeral, non-discoverable, and die when the original creator leaves the thread. There is no infrastructure that lets a student with a useful idea turn it into something the broader campus can find, use, and share.

The incumbents in the campus social space — Yik Yak (anonymous, limited utility), Fizz (anonymous gossip), university-specific apps — have not solved the creation-layer problem. They enable consumption and conversation, but not building. The "build things for each other" insight is notable: in the early Facebook era, the social graph enabled applications (FarmVille, social quiz apps, event RSVPs) built by third parties that spread virally across the campus network. That API-and-platform model collapsed under privacy regulation and platform lock-in by Facebook, but the underlying human behavior — wanting to use social apps built around a specific community's needs — never disappeared. A1Zap is attempting to reconstruct that creative layer with the AI generation tools that now make it accessible to non-programmers.

The pain is also commercial: developers who want to ship campus-specific tools have no distribution infrastructure. They have to build their own social graph from scratch — authentication, sharing mechanics, profile pages, community feeds — before their core utility is even visible to users. This infrastructure cost is the reason why most student-built tools never escape the creator's friend group. The absence of a "campus app store with distribution built in" is a genuine structural gap that neither the App Store (too generalist, too expensive to publish) nor social media platforms (not designed for utility apps) fills.

## Why This Problem Deserves a Company Now

Two forces make this the right moment. First, LLM-powered app generation has dropped the technical floor for creating interactive experiences to effectively zero — a student who can describe a problem clearly can now produce a functional tool within hours. This unlocks a population of "Social Builders" who would never have been app developers under the previous paradigm but can meaningfully create with the right scaffolding. Second, the founders bring specific prior art: they built Forage, which grew to 10 million users across 5,000+ university partnerships before a successful exit. That experience provides both the playbook for campus distribution (starting with specific schools, building ambassador networks, leveraging official university relationships) and the credibility to recruit student builders.

The timing is also driven by what failed before. Previous attempts at campus social apps succeeded at the content layer (Yik Yak, BeReal campus moments) but not the utility layer. The AI generation layer — which A1Zap appears to use to let students describe what they want to build and receive structured app templates — is what makes the utility-layer bet viable now. Without it, student builders are still gated by code literacy.

## What Customers Did Before

Before A1Zap, a student with an idea for a campus rent transparency tool (like their example Rate My Rent) had exactly two options: build it themselves using web frameworks (requiring significant coding time and no built-in distribution), or describe it on social media and hope enough people coordinated manually in spreadsheets. The university tech ecosystem is also notoriously fragmented — student governments build one-off websites that die with the graduating class; official university apps serve administrative functions, not peer-to-peer utility. Facebook Groups served as the de facto platform for campus coordination for a decade, but the demographic collapse of Facebook among Gen Z rendered that layer obsolete without a replacement.

The social cost of these workarounds is real: information asymmetry (students don't know what rent rates are reasonable), coordination failure (blocking group matching by word of mouth is inefficient and exclusionary), and lost local knowledge (the student who mapped every quiet study spot on campus graduates and the knowledge is gone). A1Zap's case studies — rent transparency, AI-powered friend group matching, study abroad planning — are all examples of information goods that exist within campus communities but have no durable, accessible infrastructure to formalize them.

## Product Mechanics

A1Zap operates on a two-sided model: app creators (Social Builders) on one side, and the campus user base who discovers and uses those apps on the other. A student creator accesses A1Zap's building tools — described as "app patterns, remix what works, or use guided building to get from idea to live link" — and produces a mini-app within the platform. This app is not a standalone binary pushed to the App Store; it lives within A1Zap's social network layer, which handles identity (campus-native authentication tied to a specific school or community), sharing mechanics (results, maps, rankings, and profiles "made to send around"), and the social graph (knowing your campus, your friends, and the groups around you).

The AI-powered app ideas tool lets a student describe campus frustrations and receive tailored mini-app suggestions. The Social Builders program is a paid fellowship track — both a Maker Track (create and launch a project) and a Creator Track (grow and distribute through content) — suggesting A1Zap is seeding supply-side creation through direct incentive structures rather than relying purely on organic enthusiasm. The community rules page reveals the maturity of the platform: it has mini-apps, shared sessions, crews, campus spaces, events, public agents, and advertising products — a substantially more complex social infrastructure than the homepage suggests. The platform already has university coverage including Harvard, UT Austin, Texas A&M, Oregon State, UMich, UNSW, and UTS, demonstrating both US and international reach.

## Key Wedge and Differentiation

The fundamental wedge is distribution embedded at the point of creation. Every other way to build a campus utility app — no-code tools, simple coding, spreadsheets — puts the creator entirely responsible for distribution. A1Zap's network provides built-in discovery because apps live within the campus social graph rather than sitting at an external URL. When a student builds a rent transparency app on A1Zap, it appears in the feed of other UT Austin students who are already on the platform. This changes the calculus for whether a creator invests time in building: if distribution is guaranteed by the platform infrastructure, the break-even point for "is it worth building this?" drops dramatically.

The founders' prior exit (Forage, YCW19) is a genuine moat in the campus market specifically. University partnerships and administrative relationships are trust-based and slow-to-build; Forage's experience across 5,000 universities means the A1Zap team has a rolodex and a proof point that most campus app startups lack. The "backed by Y Combinator" positioning is explicitly surfaced in their campus launch materials, which reinforces credibility with student audiences who follow the startup ecosystem.

## Customer Profile

A1Zap has two distinct customer profiles. The creator customer is a college student — likely an engaged, high-agency student who participates in campus organizations, has a product instinct for what peers want, but lacks deep coding experience. This person is attracted by the paid fellowship structure and by the prospect of building something that spreads virally on campus. The consumer customer is the broader student population at participating universities who discovers and uses mini-apps that address immediate needs — housing, social coordination, job information. The buyer in any monetization scenario is more likely a company or organization that wants to reach the campus audience through A1Zap's advertising product. The student user is the product in the attention-economy sense, while the creator is a prosumer who is simultaneously user and builder.

## Business Model and Pricing

No pricing information is available from public data. The Social Builders fellowship involves payment to student creators (inference: stipend or revenue-sharing model), which is a supply-side cost that A1Zap absorbs to seed content quality. The community rules reference "advertising products" and "paid placements," indicating an advertising revenue model is at least in development. The platform also references monetization for creators, suggesting a creator revenue-share model analogous to TikTok's creator fund or Roblox's developer exchange. Long-term, the most natural revenue model for this category is B2B advertising sold to brands that want to reach college students — but with the additional hook of sponsored mini-apps that provide utility rather than pure display advertising.

## Competitive Landscape

The direct competitive set is thin. Fizz and Sidechat operate in anonymous campus social but are purely content/comment-focused with no creation layer. BeReal attempted campus authenticity but failed to build a utility layer. Roblox is the best analogy for "social platform where users build games for each other," but it serves a younger demographic and its creation tools are too complex for the A1Zap use case. On the creator-side infrastructure, Glitch and Replit enable building apps but provide no social distribution layer for campus communities. The closest structural analogue is Facebook Platform circa 2007–2009 — flattering as a reference point but cautionary given how Facebook eventually defunded third-party developers. No well-funded startup appears to be directly competing in this specific "campus-native mini-app social network" space as of the data date.

## Expansion Path

A1Zap's natural expansion follows the Forage playbook: start deep in a small number of universities, build density of creator and consumer users, then expand to more campuses as the playbook is proven. The progression from campuses to cities — already hinted at in the tagline "campus or city" — would extend the model to urban young professional communities who share analogous coordination needs. International expansion is already begun (UNSW and UTS are Australian universities), suggesting the founders are moving faster on geographic spread than a purely US-first playbook would suggest. The creator economy layer (paid Social Builders) could scale into a professional creator class if the platform grows large enough, analogous to how early YouTube and Roblox created careers for top creators.

## What Is Missing from Public Data

User counts, active creators, and mini-app engagement metrics are not disclosed. There is no public information on revenue or whether any of the monetization channels are live. The technical architecture of the mini-app generation tool — specifically whether it uses LLM code generation or structured templates — is not documented publicly. The specific stipend or compensation amounts offered to Social Builders are not disclosed. The relationship between "A1Base" (referenced in the LinkedIn and email addresses) and "A1Zap" (the consumer product) is not explained publicly — specifically whether A1Base is a separate developer API product and how it relates to the consumer product strategy.

## Founder Interview Questions

1. You previously built Forage to 10M users and 5,000+ university partnerships — what specifically are you doing differently with A1Zap's go-to-market that you learned from Forage, and what did Forage do wrong that you are correcting?
2. What does the supply/demand ratio look like on your most active campuses — how many creators are building for how many consumers, and what does creator retention look like after their first app launches?
3. The product references A1Base as the underlying infrastructure — is A1Base a separate product being sold to developers, and if so, how does that business relate to the consumer-facing A1Zap?
4. What percentage of mini-apps built on A1Zap achieve 100+ active users within 30 days, and what distinguishes the apps that spread from those that don't?
5. The paid Social Builders program is a supply-side subsidy — what is the path to organic creator motivation without financial incentives, and at what scale does organic creation become self-sustaining?
6. How do universities react to A1Zap operating on their campuses — are there official university relationships or partnerships, or is this entirely student-driven without institutional endorsement?
7. The advertising product referenced in your community rules — is that live, and if so, what CPMs are you achieving and from what types of advertisers?
8. What happens to A1Zap apps when a student who built them graduates — is there a succession mechanism, or does the utility infrastructure die with the cohort?
9. You describe both a Maker Track and a Creator Track for Social Builders — which has produced better outcomes so far in terms of app growth, and what does that tell you about the relative importance of building versus distribution skills on campus?
10. If Facebook or Instagram launched a direct competitor to A1Zap's campus mini-app concept with their existing social graph, what is the specific reason you believe A1Zap survives and wins?
