# Investment Memo: Streamable

**Batch:** F24 | **Status:** Active | **Team:** 4 | **Location:** San Francisco, CA
**Website:** https://streamable.run | **YC Profile:** https://www.ycombinator.com/companies/streamable

---

## 1. Industry Reality and Underlying Pain

IRL (In Real Life) streaming -- live-streaming from real-world locations using mobile setups
rather than studio environments -- has become one of the fastest-growing content formats on live
streaming platforms (Twitch, Kick, YouTube Live). IRL streamers broadcast from outdoor locations,
events, travel destinations, and urban environments, attracting large audiences through the
authentic, unscripted nature of the format. Top IRL streamers command tens of thousands to
hundreds of thousands of concurrent viewers.

The technical challenge of IRL streaming is fundamentally different from desktop streaming. A
desktop streamer sits in a controlled environment with a wired internet connection, consistent
hardware, and a predictable signal path. An IRL streamer is mobile, dependent on cellular
networks (4G/5G), subject to signal dead zones, environmental interference, RF congestion at
events, and unpredictable bandwidth fluctuations. The difference between a good stream and a bad
stream comes down to infrastructure -- and the infrastructure available to most IRL streamers is
the same generic setup designed for desktop use cases.

The specific pain points are: (1) stream drops when cellular signal fluctuates, which disconnects
viewers and ends the stream, requiring a restart and losing accumulated viewership momentum;
(2) inability to switch between mobile and desktop sources without ending the stream; (3) poor
video quality under variable network conditions; (4) DDoS attacks targeting popular streamers
who expose their IP address; (5) lack of collaborative streaming tools for multi-creator content;
and (6) no easy way to monetize through brand integrations without complex technical setups.

---

## 2. Why This Problem Deserves a Company Now

IRL streaming as a major content format has emerged primarily in 2021-2024, with the growth of
Kick (founded 2022) as a Twitch competitor and the rise of high-profile IRL streamers
demonstrating the commercial potential of the format. Production quality expectations have risen
alongside viewership -- what was acceptable in 2020 (dropped streams, poor quality) is now a
competitive disadvantage.

The enabling technology is better cellular infrastructure. 5G rollout has made reliable mobile
streaming more feasible in major metropolitan areas, but the software layer to manage
multi-carrier bonding, adaptive bitrate streaming, and stream resilience has not kept pace.
Streamable is building that software layer specifically for the IRL use case at a moment when
the audience for IRL content has reached sufficient scale to support a B2C subscription business.

The second timing factor is creator economy maturation. Professional IRL streamers now treat
streaming as a business -- they have managers, brand partnerships, production teams, and revenue
streams that depend on stream reliability. The willingness to pay for professional infrastructure
tools has correspondingly increased. The presence of Lefty (production for Adin Ross) and SamHam
(production for The Sidemen) among Streamable's users indicates penetration into high-production-
value creator ecosystems where reliability failures have direct financial consequences.

---

## 3. What Customers Did Before

Before Streamable, IRL streamers managed reliability challenges through:

- **Restream and generic RTMP services:** General-purpose multi-platform streaming tools designed
  for desktop streamers that do not address IRL-specific reliability challenges.
- **LiveU and TVU bonding devices:** Professional cellular bonding hardware used by broadcast TV
  for live remotes. These devices bond multiple cellular connections for reliability but cost
  $3,000-$15,000+ upfront for hardware and $300-$1,000/month for data plans. Practical for
  professional broadcast teams but inaccessible for individual creators.
- **Manual stream restart workflows:** When a stream dropped due to signal loss, streamers would
  end the session, restart their software, and re-go-live -- losing the accumulated viewer
  session and VOD continuity.
- **Custom BRB scenes:** Manually configured OBS scenes showing a Be Right Back graphic to hold
  viewers during interruptions, with no automated clip playback.
- **VPN services for DDoS protection:** Some streamers used VPNs to hide their IP, but VPNs
  add latency and reduce stream quality.
- **Screen share or remote desktop tools for team collaboration:** Significant latency making
  real-time stream adjustments during live broadcasts difficult.

---

## 4. Product Mechanics

Streamable operates as a cloud-based streaming infrastructure platform specifically engineered
for IRL streaming. The product set:

- **Premium dedicated streaming servers:** Each customer gets a dedicated cloud server (not
  shared infrastructure) optimized for live streaming, launched within 30 seconds. Dedicated
  architecture means other users cannot affect server or stream performance.
- **100% Stream Drop Protection:** When a streamer loses cellular connection mid-stream,
  Streamable prevents the stream from ending on the platform side. Viewers see a clips player
  showing the streamer's pre-loaded highlights rather than a dropped stream notification. When
  connection resumes, the live stream picks back up seamlessly without requiring a restart.
- **Smart stream buffers:** Adaptive buffering that smooths out variable bitrate delivery under
  unstable cellular conditions, delivering a cleaner viewing experience despite backend signal
  fluctuations.
- **Desktop + IRL without ending:** Allows switching between a mobile IRL source and a desktop
  OBS source without ending the stream -- critical for streamers who move between outdoor and
  indoor content in a single session.
- **Multiple simultaneous destinations:** Stream to Twitch, Kick, YouTube, and custom RTMP/SRT
  endpoints simultaneously, started and stopped independently, even while live.
- **Horizontal + vertical simultaneous streaming:** The vertical editor converts a horizontal
  stream into a vertical format simultaneously, enabling the same stream to serve both Twitch
  (horizontal) and TikTok/Instagram Reels (vertical) audiences.
- **Remote OBS:** A cloud-hosted OBS instance accessible by production teams from anywhere via
  browser, eliminating remote-desktop latency for moderators and team members.
- **Streamable Instant Connect:** QR code-based ingest connection enabling immediate connection
  from phones, professional cameras (LiveU, TVU), drones (DJI), and other hardware.
- **Live ingest sharing:** Real-time ingest sharing between streamers for collaborative streams
  via QR code.
- **DDoS protection:** Cloudflare integration protecting stream infrastructure from attacks
  targeting popular streamers.
- **Brand Partnership Network:** Opt-in brand advertising inserted via browser source in Remote
  OBS, creating a monetization channel for qualifying streamers.

---

## 5. Key Wedge and Differentiation

Streamable's primary wedge is **IRL-specific reliability engineering** -- specifically the stream
drop protection and smart buffering that address the primary technical pain of mobile streaming.
No other consumer-facing streaming platform addresses stream drops with an automated clips player
fallback specifically designed for the IRL scenario.

The secondary wedge is **the dedicated server architecture**. Shared streaming relay
infrastructure (used by most alternatives) means a popular streamer running a major event can
experience quality degradation due to other users on the same servers. Dedicated infrastructure
per user eliminates this problem and is a key quality differentiator for professional streamers
who cannot afford infrastructure failures during peak viewership moments.

The third wedge is **top-of-market creator relationships**. The presence of production teams for
Adin Ross and The Sidemen (two of the largest creator ecosystems in the world) as customers is a
significant social proof signal. IRL streaming is a market where word-of-mouth and streamer
community reputation drive adoption -- production team endorsements from the highest-profile
creator organizations create powerful top-down adoption momentum.

---

## 6. Customer Profile

**Primary buyers:** Individual IRL streamers and their production teams on Twitch, Kick, and
YouTube Live.

**User segments:**
- **Professional IRL streamers (top of funnel):** Full-time creators with 10K+ concurrent
  viewers, often with production teams. High willingness to pay, high sensitivity to quality,
  strong word-of-mouth influence. Key examples: production teams for Adin Ross, The Sidemen.
- **Semi-professional streamers (core market):** Part-time-to-full-time creators with
  1,000-50,000 followers doing regular IRL content. The volume opportunity.
- **Hobbyist streamers:** Casual IRL streamers who do occasional IRL content. Lower willingness
  to pay but large addressable universe.

**Platform mix:** Twitch is the primary live streaming platform by audience size, with Kick as
a fast-growing challenger. YouTube Live is a secondary market. The multi-destination feature
addresses the reality that professional streamers often stream to multiple platforms
simultaneously.

**Community signals:** 1,000+ active streamers on the platform, Discord community, social
media presence at @streamablerun. Community-led growth is the natural go-to-market for creator
tools.

---

## 7. Business Model and Pricing

Streamable offers pass-based pricing (Advanced Pass, Max Pass) in single stream and 3-stream
pack configurations. Specific pricing numbers are not publicly disclosed, but the pass model
captures both one-time event users (who need premium infrastructure for a single major stream)
and recurring users (who buy passes regularly). It is likely layered alongside a subscription
tier for professional streamers who need continuous infrastructure.

Given 1,000+ streamers and a F24 YC vintage with 4 employees, estimated ARR is likely in the
$500K-$2M range, though this is speculative. The Brand Partnership Network represents an
additional revenue stream if Streamable can scale qualified streamer inventory for brand
campaigns -- potentially transforming from an infrastructure subscription to an infrastructure
+ creator monetization platform.

---

## 8. Competitive Landscape

**Direct streaming infrastructure competitors:**
- **Restream:** Multi-platform streaming tool with large user base but designed for desktop
  streamers; does not address IRL-specific reliability challenges.
- **Meld Studio, Castr, Splitstream:** Multi-platform streaming tools without IRL-specific
  features.
- **Lightstream, Melon:** Browser-based streaming tools focused on collaborative desktop
  streams.

**Adjacent hardware competitors:**
- **LiveU, TVU Networks, Teradek:** Professional cellular bonding hardware for broadcast-grade
  mobile streaming. Hardware-first approach at $3,000-$15,000+; not accessible for individual
  creators. Potential integration partners -- Streamable already lists LiveU and TVU as
  compatible devices via Instant Connect.

**Platform native features:** Twitch, YouTube, and Kick each have stream management tools,
but none offer IRL-specific reliability features (drop protection, mobile-to-desktop switching,
cellular buffering).

**New entrant threat:** A well-funded creator tools company (StreamElements, Streamlabs) could
build IRL-specific features. But IRL infrastructure is more technically complex than traditional
streaming software -- the dedicated server architecture, cellular bonding support, and edge
deployment requirements represent genuine technical barriers.

---

## 9. Expansion Path

**Near-term (1-2 years):** Deepen the product for the top 1% of IRL streamers -- the Adin Ross
and Sidemen production teams -- to maximize community signal. Build out the Brand Partnership
Network as a genuine creator monetization channel. Grow to 10,000+ active streamers through
creator community word-of-mouth and social proof from high-profile users.

**Medium-term (2-4 years):** Expand beyond IRL streaming into adjacent live content formats:
sports commentary creators, live shopping (TikTok Shop Live, YouTube Shopping Live), event
broadcasting, and music performance streaming. The underlying infrastructure (reliable cloud
streaming servers, multi-destination delivery, remote collaborative production) applies across
all live content categories.

**Long-term (4+ years):** Streamable becomes the production infrastructure layer for the
creator economy's live video layer -- the AWS equivalent for live streaming. The Brand
Partnership Network scales into a programmatic creator monetization platform with Streamable
controlling significant inventory across its streamer base.

M&A vector: Streamlabs (acquired by Logitech), StreamElements, or a platform like Kick or
Twitch could find strategic value in acquiring a professional IRL streaming infrastructure
company with proven creator relationships.

---

## 10. What Is Missing from Public Data

- **Detailed pricing:** The pricing page shows pass tiers (Advanced, Max) but not specific
  dollar amounts, making unit economics impossible to assess.
- **Revenue metrics:** No public ARR, MRR, or growth rate data. The 1,000+ streamer figure
  is an impressive community signal but does not indicate revenue scale.
- **Retention and churn:** In creator tools, seasonal churn is significant -- streamers take
  breaks, switch platforms, or stop streaming entirely. What is the monthly active rate among
  registered users?
- **Stream reliability benchmarks:** What is the actual stream drop prevention success rate?
  How many drops per 1,000 hours of streaming are prevented by the Streamable infrastructure
  vs. occurring anyway?
- **Technical infrastructure costs:** Dedicated server-per-user architecture is more expensive
  than shared infrastructure. What are compute costs as a percentage of revenue, and what is
  the path to gross margin expansion?
- **Brand Partnership Network status:** Is the brand partnership network live and generating
  revenue, or is it an announced feature in early pilot?

---

## 11. Founder Interview Questions

1. Stream drop protection is your flagship feature. Walk me through the technical
   architecture: when a streamer loses cellular connection, exactly what happens on the server
   side, how is the clips player triggered, and how does the system detect when the live
   stream has resumed? What is the average outage duration that Streamable can bridge
   successfully?

2. You have 1,000+ active streamers. What does the paid conversion rate look like -- of
   registered users, what percentage are paying customers? And of paying customers, what is
   the monthly retention rate?

3. The dedicated-server-per-user architecture is a meaningful quality differentiator but also
   a significant cost driver. What are your current server costs as a percentage of revenue,
   and what is your path to the gross margins typical of SaaS infrastructure businesses?

4. The Adin Ross and Sidemen production teams are using Streamable -- how did those
   relationships develop? Are they paid customers, and do they have any formal partnership
   or ambassador arrangements with you?

5. The Brand Partnership Network is described as a key feature. Is it live and generating
   revenue today? How many brands are active, what CPM rates are you seeing, and what are
   the qualifying criteria for streamers to access the network?

6. Nang Ang and Manav Bokinala -- what in your backgrounds specifically made you the right
   team to build IRL streaming infrastructure? Did either of you have personal experience
   as IRL streamers before starting the company?

7. You previously launched vly.ai (automated full-stack web development) before pivoting to
   Streamable. What did you learn from vly.ai, and what specifically made you choose IRL
   streaming infrastructure as the pivot?

8. The multi-destination streaming feature potentially puts you in conflict with platform
   exclusivity agreements that some top creators sign. Has this created any tension with
   platforms or with specific creator customers?

9. Kick and TikTok Live are growing rapidly as Twitch alternatives. How is the platform
   distribution of your streamer base shifting, and how do you stay platform-agnostic as
   the live streaming market evolves?

10. What does the path to 10,000 active paying streamers look like from 1,000? Is growth
    primarily organic through creator communities, or are you investing in paid acquisition
    or influencer partnerships? What is your current CAC and payback period?
