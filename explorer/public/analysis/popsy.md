# Investment Memo: Popsy

**Company:** Popsy
**Batch:** YC S22
**Stage:** Active (post-pivot)
**Location:** Ljubljana, Slovenia
**Team Size:** 2
**Website:** popsy.ai (currently returning Site Not Found)
**Founders:** Miha Mlakar (co-founder Tingles YC W18), Mourad Mourafiq

---

## 1. Industry Reality and Underlying Pain

Outbound sales has become a volume game with rapidly diminishing returns. Cold email open rates have fallen below 20% on average and continue declining as inboxes grow more sophisticated and regulations like CAN-SPAM and GDPR tighten the playbook. LinkedIn outreach suffers from connection request fatigue. Against this backdrop, Reddit has emerged as a uniquely valuable hunting ground: it hosts 70-plus million daily active users organizing themselves into communities of explicit interest and intent. Posts in subreddits like r/startups, r/SaaS, r/smallbusiness, and thousands of niche verticals reveal real buying signals. Someone asking what is the best tool for a specific workflow is functionally raising their hand. The underlying pain is the gap between that signal and the personalized outreach required to convert it into a sales conversation. Manual Reddit prospecting is painstaking: reading thread context, understanding the poster's situation, crafting a response that does not read as spam, respecting community norms, and executing at scale is simply beyond what a two-person sales team can do without significant tooling.

## 2. Why This Problem Deserves a Company Now

Three forces are converging to make Reddit-native lead generation viable in 2024-2026. First, Reddit has grown into a top-five search destination, particularly for product discovery and peer recommendations. Its content is trusted in ways that brand content is not. Second, large language models have reached a capability threshold where they can read a Reddit thread, synthesize the poster's likely situation, and craft a contextually appropriate DM without sounding robotic. Third, Reddit's API strategy changes post-2023 forced the ecosystem to consolidate, leaving a gap for purpose-built B2B tools with proper API access and platform compliance. The combination of available signal, capable AI, and a relatively uncrowded channel creates a timing window that did not exist before 2023.

## 3. What Customers Did Before

Before Popsy, outbound-focused teams addressed Reddit in ad hoc ways: a sales rep or founder would manually monitor 10-20 relevant subreddits, spot relevant posts, and write individual DMs — yielding perhaps one or two personalized messages per hour of manual work. Others relied on broader social listening tools like Mention, Brandwatch, or Sprout Social, which surface mentions but offer no outreach automation. A third cohort ran keyword alerts via Google or IFTTT for Reddit terms but had no mechanism to respond at scale. None of these approaches were purpose-built for B2B outbound; they were workarounds built on infrastructure designed for brand monitoring, not sales prospecting.

## 4. Product Mechanics

Based on available information, Popsy's AI crawls Reddit continuously, monitors targeted subreddits and keyword triggers relevant to a customer's category, and identifies posts signaling buying intent or relevant pain. It then generates hyper-personalized DMs incorporating specific context from the target's post — their described situation, the community they are posting in, and the product's value proposition — before delivering outreach. The hyper-personalized framing suggests the AI synthesizes thread context to produce messages that reference what the prospect actually said rather than filling a static template. The degree to which Popsy handles Reddit API compliance, account rotation, rate limiting, and response tracking determines whether this is a durable product or a brittle automation. The company's original YC launch was as a Notion-based no-code website builder, representing a significant pivot to the current Reddit lead generation positioning.

## 5. Key Wedge and Differentiation

The wedge is channel novelty combined with personalization depth. Reddit as a B2B outbound channel is structurally underexploited relative to email and LinkedIn because the manual effort to prospect there has been prohibitive. If Popsy can automate that effort while maintaining message quality that clears community and platform spam filters, it occupies a defensible niche. The differentiation from generic AI outreach tools such as Apollo, Amplemarket, and Smartlead is the Reddit-specific context layer: those tools have no mechanism to understand subreddit culture or thread nuance. The pivot away from the Notion website builder suggests the founders tested a market and found this pain sharper, which is a credible signal of founder-led product discovery.

## 6. Customer Profile

Early adopters are likely solo founders and small sales teams at B2B SaaS companies selling to SMBs, developer tools, or startup-adjacent products — categories where Reddit communities are particularly rich and where peer recommendations carry significant weight. The profile is someone who has already tried cold email and found the return insufficient, who has some familiarity with Reddit as a platform, and who needs outbound leads at a volume they cannot generate manually. Secondary targets could include digital marketing agencies running outreach campaigns on behalf of multiple clients. The Ljubljana, Slovenia base suggests an initially European customer base with English-speaking international expansion.

## 7. Business Model and Pricing

No pricing data is publicly available. The likely model is a SaaS subscription tiered by number of leads generated per month, number of active campaigns, or number of connected Reddit accounts. A usage-based component tied to DM volume is also plausible. Given the two-person team and Slovenia base, pricing is probably in the $100-500 per month range for SMB customers, potentially with a free trial or freemium tier to drive discovery. The revenue ceiling per customer is modest given the target profile, making conversion rate and churn management critical to unit economics.

## 8. Competitive Landscape

Direct competitors in the Reddit-specific outbound space are limited but emerging: tools like Trigify, ReachOut.ai, and newer AI SDR platforms have begun adding social listening components. The broader competitive set includes: (1) general AI SDR platforms such as Amplemarket, Apollo AI, Smartlead, and Instantly that cover email and LinkedIn but lack Reddit-specific context; (2) social listening tools like Brandwatch and Mention that surface mentions without outreach automation; (3) manual outreach agencies that do Reddit prospecting as a service. Reddit itself is a wildcard: its advertising product and API policies could either restrict or legitimize Popsy's approach. LinkedIn Sales Navigator continues expanding its intent signal capabilities, representing indirect pressure on the broader intent-based outreach market.

## 9. Expansion Path

The natural expansion path is to become the platform for social-native B2B lead generation beyond Reddit — extending to Twitter/X, Quora, niche forums, and Discord communities. Each new channel adds intent signal sources. Geographic expansion is relatively frictionless given the digital nature of the product. Vertically, Popsy could build domain-specific models for different buyer communities such as developer tools, fintech, and HR tech that understand category-specific language and subreddit culture. A managed services layer that operates Reddit outreach campaigns on behalf of customers is another monetization lever. Building an analytics layer revealing which subreddits and post types convert best would increase stickiness.

## 10. What Is Missing from Public Data

The most significant gap is the product's current state: the website is returning a Site Not Found error, raising questions about whether Popsy is operational, mid-pivot, or winding down. There is no data on customer count, revenue, conversion rates, or whether the Reddit DM approach has survived Reddit's 2023 API policy changes and ongoing enforcement actions. The pivot from a Notion-based website builder to Reddit lead generation is substantial and unexplained — understanding what triggered it and what was learned from the first product is essential context. There is no information on how Popsy handles Reddit's Terms of Service around automated messaging, which is a material legal and operational risk.

## 11. Founder Interview Questions

1. The website is currently returning a Site Not Found error — what is the current operational state of the product, and how many active paying customers do you have today?
2. Popsy launched at YC as a Notion-based no-code website builder. What specifically did you learn from that product that led you to pivot to Reddit lead generation, and how did that pivot happen?
3. How does Popsy navigate Reddit's Terms of Service and API policies around automated messaging at scale, and what happens when accounts get flagged or banned?
4. What is the typical conversion rate from Reddit DM sent to reply, and from reply to qualified sales conversation, for your current customers?
5. Who are your first paying customers, and what category are they selling into — what specifically makes Reddit a strong outbound channel for that category?
6. How does your AI generate the personalization — what context from the thread does it incorporate, and how do you prevent messages from feeling robotic or spammy to recipients and subreddit communities?
7. What is monthly recurring revenue today, and what does retention look like at the 3-month and 6-month marks?
8. Given a team of two, what is your current customer acquisition strategy — how are you finding and closing new users?
9. What is the primary reason customers churn, and what have you changed in the product in response to that signal?
10. Do you see Popsy as a standalone Reddit tool or as the first channel in a broader multi-channel social prospecting platform — and if the latter, what is your sequencing rationale for adding the next channel?
