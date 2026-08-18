# Investment Memo: Narrative

**Batch:** F25 | **Stage:** Pre-Seed | **Team:** 3 | **Location:** New York City, NY
**Founders:** Erik Vank (ex-Apple), Victor Chapman, Aryan Sawhney (ex-RevisionDojo F24, Haleum W25)
**Notable:** AI-powered sports highlights in under 30 seconds; Sports Video Group coverage

---

## 1. Industry Reality and Underlying Pain

Sports media production is caught between two irreconcilable demands. Fans want content faster than ever -- the expectation set by social media is highlights appearing on X, Instagram, and TikTok within seconds of the moment occurring, across all platforms simultaneously, in format-appropriate cuts for each channel. Meanwhile, the traditional production workflow for creating a highlight clip is manual and slow: an editor watches footage, identifies the moment, cuts the clip, adds graphics, exports to format, writes a caption, and posts -- a process that takes 20-60 minutes per clip and requires skilled staff working through the full broadcast window.

The math does not work. A single sports event generates dozens of highlight-worthy moments. Professional broadcast teams might produce 5-10 highlights per game. The gap between what fans want (comprehensive, fast, multi-platform coverage) and what human editors can produce (limited, delayed, single-platform prioritization) is large and growing as the number of streaming platforms, teams, and leagues demanding content multiplies.

The problem is most acute below the top tier. Major leagues have large production staffs. But D1 college sports, minor leagues, regional sports networks, international leagues, and the long tail of smaller sports properties have tiny or no production staffs and go underserved.

---

## 2. Why This Problem Deserves a Company Now

Three technical capabilities have matured simultaneously: (1) video understanding models can now identify game events (goals, touchdowns, dunks, key plays) with sufficient accuracy from broadcast footage without requiring manual tagging; (2) generative video tools can handle clip cutting, format adjustment, and basic graphic overlay at model speed rather than render speed; and (3) distribution APIs for major social platforms (Instagram, X, TikTok, YouTube) are stable and allow automated publishing workflows. The combination enables an end-to-end pipeline from live broadcast to published highlight in under 30 seconds -- a timeline that was technically impossible three years ago.

---

## 3. What Customers Did Before

Broadcasters, teams, and leagues without large production staffs used three options before Narrative. First, they hired freelance editors on a game-by-game basis -- expensive, quality-inconsistent, and unable to deliver at social media speed. Second, they licensed clips from the league's own production team, where that existed -- but this gave the league control over what highlights were surfaced and limited editorial independence. Third, they simply did not produce digital highlights, accepting that their social presence would lag the moment. For smaller properties, option three was the default: their Instagram might post a single highlight per game, 2-3 hours after the event ended, without consistent formatting or platform optimization.

---

## 4. Product Mechanics

Narrative takes a live broadcast feed as input. AI video understanding identifies key moments based on sport-specific event detection (scoring plays, big defensive stops, momentum shifts). The system cuts clips, adjusts for platform format (vertical for TikTok and Stories, horizontal for YouTube and X), adds branded graphics and lower thirds, and outputs a publish-ready package. The full pipeline runs in under 30 seconds from the moment identified to publish-ready output.

The Cursor for Professional Video Editors framing from the YC launch implies the product is designed as a professional tool that augments editors rather than replacing them entirely. Human editors set parameters, templates, and editorial guidelines, and Narrative handles the execution.

The company describes automating both creation and distribution -- the distribution layer (routing to specific platform accounts with appropriate metadata, captions, and scheduling) is often as painful as the creation workflow and is a meaningful part of the value proposition.

---

## 5. Key Wedge and Differentiation

The wedge is speed combined with broadcast-quality output. There are social media automation tools (Lately, Sprout Social) and video editing AI tools (Descript, Runway), but none deliver a sports-specific, broadcast-quality highlight production pipeline from live feed to published clip in 30 seconds. The sports-specific event detection models -- knowing when a goal happens in football vs. a slam dunk in basketball vs. a strikeout in baseball -- require domain-specific training that is a real barrier for generic video AI tools.

Aryan Sawhney has been through YC programs twice before (RevisionDojo F24, Haleum W25), which suggests execution credibility and network access. Being based in New York City is a genuine advantage in sports media -- the major broadcast networks, sports agencies, and league offices are concentrated there.

---

## 6. Customer Profile

Three distinct customer tiers:

Tier 1 (largest, most complex): Major broadcasters and league rightsholders (ESPN, regional sports networks, major professional leagues). These have existing production infrastructure but want AI to accelerate the long tail of game content and extend to additional platforms. Sales cycle is long;

Tier 2 (best near-term commercial opportunity): Mid-tier professional sports properties -- minor league baseball teams, lower-division soccer clubs, international sports leagues, D1 college sports programs. These have significant fan interest but no production infrastructure and can make purchasing decisions faster.

Tier 3 (volume play): Amateur and semi-professional sports -- youth leagues, club sports, regional amateur competitions. Enormous by count but very low willingness to pay; likely requires a self-serve or near-free model.

---

## 7. Business Model and Pricing

Pricing is not publicly disclosed. Logical models for this category:

- **SaaS subscription per team or broadcaster:** Monthly or annual fee for access to the highlight production pipeline, potentially tiered by number of events processed or platforms published to.
- **Per-event pricing:** A flat fee per game or event processed -- appealing to smaller properties with irregular schedules.
- **Revenue share:** A percentage of incremental social media revenue generated from AI-produced content. This aligns incentives but is difficult to attribute and measure.

Comparable tools in adjacent markets charge $2,000-$10,000/month for mid-tier sports properties and $50,000-$500,000/year for major broadcasters.

---

## 8. Competitive Landscape

- **Grabyo:** Cloud-based broadcast production and social clipping platform. Has sports clients but is not AI-native; more of a manual production tool with cloud collaboration.
- **WSC Sports:** AI sports highlight production company focused on automating sports video for digital distribution. Has been operating since 2012 and has relationships with major leagues (NFL, NBA, MLB). This is the most significant existing player Narrative must displace.
- **Genius Sports:** Sports data and broadcast technology; different core use case (betting/media data).
- **Deltatre:** Broadcast production software and services for sports; enterprise-focused, complex.
- **Runway / Descript / CapCut:** General video AI tools not optimized for sports-specific, broadcast-capable, live feed workflows.

WSC Sports is the primary competitive concern. They have a head start, existing contracts, and significant funding. Narrative must articulate a clear reason why a new customer would choose Narrative over WSC Sports.

---

## 9. Expansion Path

Near-term: establish a reference customer base among mid-tier sports properties -- minor leagues, international soccer, college sports -- who are underserved by incumbent solutions.

Medium-term: expand into adjacent sports content types -- pre-game previews, post-game analysis packages, player profile videos, fan engagement content. The same underlying video understanding and production pipeline is reusable.

Long-term: the platform could expand from sports into other live event categories -- esports, concerts, news events, corporate events -- where the same real-time clip-and-distribute workflow is valuable.

International expansion is a natural path: soccer globally is an enormous market underserved by US-centric incumbent tools.

---

## 10. What Is Missing from Public Data

- How many paying customers are live, and what is monthly or annual revenue?
- What is the specific technical approach to event detection -- computer vision, audio signals (crowd noise), or a combination? What is the false positive rate for highlight identification?
- How does Narrative handle rights management? Sports broadcast rights are extremely complex, and distributing AI-generated clips without proper rights clearance is a significant legal risk.
- WSC Sports has been doing this for 12 years and has major league contracts. What is the win/loss record against WSC in any competitive situations?
- The 30 seconds claim -- is that end-to-end (live event detection through published post) or only the clip production time? What is the latency on the live feed ingestion?
- What is Erik Vank's specific Apple background in the context of sports or video production?
- Is the platform self-serve or does it require integration work for broadcast feed ingestion?

---

## 11. Founder Interview Questions

1. WSC Sports has been doing AI sports highlights since 2012 and has contracts with major leagues. Why would a broadcaster or team choose Narrative over WSC Sports today, and what is your actual win/loss record against them in competitive situations?

2. Sports broadcast rights are notoriously complex -- highlight distribution rights, clip licensing, platform restrictions. How does Narrative handle rights management, and have you encountered any situations where a customer could not distribute AI-generated clips because of rights constraints?

3. Your 30 seconds claim is the headline. Break it down: what is the latency from a live event occurring in a game to a clip being available for publishing? What are the bottlenecks, and where is there room to improve?

4. Event detection is the hard technical problem -- correctly identifying a goal, a dunk, or a touchdown in real time from broadcast footage. What is your detection accuracy across different sports, and how do you handle edge cases (own goals, disallowed scores, sport-specific events)?

5. Erik, you came from Apple. What specifically at Apple -- was it in video production infrastructure, QuickTime, Apple TV, or something else -- and how does that experience directly apply to what Narrative is building?

6. The Cursor for Professional Video Editors framing implies augmentation rather than automation. When a professional editor at a broadcaster uses Narrative, what are they still doing manually, and what has the AI automated?

7. Your three founders each bring different backgrounds. How are you dividing responsibilities, and which founder is most focused on direct customer acquisition and sales?

8. Who is your earliest paying customer, and how did you get them? What did the sales process look like, and what was the deciding factor for them?

9. College sports is an interesting potential market given NIL rules and new media rights. Are you pursuing D1 college sports programs, and what is the appetite from athletic departments?

10. If a major broadcaster like ESPN came to you tomorrow and said they want to use Narrative for all MLS games, what would you need to deliver that reliably at scale, and what are the operational bottlenecks today?
