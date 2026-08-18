# Autumn AI — VC Analyst Investment Memo

**YC Batch:** W26 (Winter 2026) | **Location:** San Francisco, CA | **Category:** Sales Intelligence / GTM AI
**Team:** 2 founders (Vishnu Sampathkumar, Shiv Kampani) | **Founded:** 2025 | **Website:** https://autumnai.com
**Data Confidence:** Low-Medium — YC profile and website provide high-level description, product positioning evolved between launches, and no external data on customers, revenue, or technical architecture is available.

---

## Industry Reality and Underlying Pain

Go-to-market teams — specifically SDRs, AEs, and growth marketers — spend a disproportionate share of their time on research work that does not directly generate revenue. Before reaching out to a prospect, a competent salesperson will check recent LinkedIn activity, look for relevant blog posts or GitHub commits, scan for news mentions, review job postings for hiring signals, and look for trigger events such as funding rounds or leadership changes that might make a conversation timely. This research process, done manually, can consume 20 to 40 minutes per prospect. At scale, across a 20-person SDR team sending 100 outreach sequences per week, this represents thousands of hours of annual labor — labor that is both expensive and chronically under-resourced, leading most teams to skip much of the research and send generic, low-quality outreach.

The buyer-side market has also become dramatically more competitive and noise-saturated. Decision-makers at target companies receive dozens of cold emails and LinkedIn messages per week. The signal-to-noise ratio has collapsed, and the only way to break through is with outreach that demonstrates genuine awareness of the prospect's current context. Sales intelligence tools such as ZoomInfo, Apollo, and LinkedIn Sales Navigator primarily solve the contact data problem — finding the email address and phone number of a person in the right role — but they do not solve the signal intelligence problem. They do not tell you that a specific prospect posted about a pain point your product addresses, or that their company just published a job description signaling a technology investment you can accelerate.

## Why This Problem Deserves a Company Now

The timing argument rests on two structural changes. First, the breadth of public signal data has expanded dramatically. GitHub commits, LinkedIn posts, Substack publications, podcast appearances, conference talks, product changelogs, and Reddit comments all constitute behavioral signals that reveal genuine professional context. Five years ago, processing this signal volume at the level of individual people across an entire ICP was technically infeasible. Today, with large language models capable of extracting semantic intent from unstructured text at scale, it is both feasible and fast.

Second, the demand for personalization at scale is acute because generic outreach has become structurally ineffective. Companies that demonstrate genuine context — that they read a prospect's post, saw their GitHub contribution, or noticed their company's hiring pattern — command meaningfully higher response rates. Autumn AI is building toward a future where this context is assembled automatically and delivered as a real-time feed, enabling GTM teams to focus on conversation rather than research.

## What Customers Did Before

GTM teams have tried to solve this problem through manual research, VA-assisted research, and point tools. Manual research by SDRs is the most common approach but does not scale and varies significantly in quality. Virtual assistant services can produce research at lower cost but introduce latency — a prospect signal discovered 48 hours after posting is often already stale. Point tools like Bombora or G2 provide intent signals based on content consumption but are probabilistic and lack the individual-level specificity that Autumn AI claims to provide.

The deeper workaround is simply forgoing research-based personalization altogether and relying on product differentiation and mass volume to generate pipeline. Many sales teams operate this way by necessity, treating outreach as a numbers game rather than a quality game. This strategy is becoming increasingly ineffective as the volume of cold outreach has exploded with AI-assisted writing tools.

## Product Mechanics

Autumn AI monitors a broad set of public data sources — posts, commits, blogs, and announcements — in real time and indexes them at the individual person level. The customer defines their ICP and specifies the signals that are relevant to their business: mentions of a specific pain point, technology stack changes, hiring signals in job descriptions, or engagement with competitor content. Autumn's system then delivers a filtered, condensed feed of real-time matches — specific people in the ICP who have exhibited specified signals, with context attached.

The website describes the product as resolving fragmented information on the web into an index of every person in the world, capturing their relationships, work history, contact info, and digital footprint. This broader framing suggests Autumn AI is building a comprehensive person-intelligence layer rather than just a signal-monitoring tool — a more ambitious technical project that would create a proprietary entity graph of professional identities across the public internet. That underlying index would be valuable across use cases beyond sales (fraud detection, expert sourcing, academic research) and represents the long-term defensibility of the platform.

## Key Wedge and Differentiation

The differentiation claim is real-time signal intelligence at the individual person level, versus the company-level or probabilistic intelligence that existing tools provide. ZoomInfo and Apollo provide contact data with some firmographic filters but do not surface behavioral signals. Bombora and similar intent data providers operate on aggregated web traffic signals that are lagged and company-level. LinkedIn Sales Navigator provides some signal visibility but is limited to LinkedIn's own data and does not integrate GitHub, Substack, public blog posts, or developer community signals.

The technical moat, if it can be built, is the breadth and freshness of the underlying index. A system that has indexed millions of professional identities across dozens of public signal sources, with continuous updates, is expensive to replicate and creates a data advantage that compounds over time. The challenge is that this is also an infrastructure-intensive problem — crawling, deduplicating, and maintaining a real-time index of web-scale data is not a product that can be shipped in weeks, raising questions about the depth of the current technical implementation versus the long-term vision.

## Customer Profile

The primary buyer is a VP of Sales, Head of Growth, or RevOps leader at a B2B company with an outbound sales motion. Companies with complex ICPs in technical markets — developer tools, security, infrastructure, fintech — are the most natural early customers because their prospects generate rich public signals that Autumn can surface. The evaluation criterion is simple: does the signal feed surface genuinely timely, relevant leads that the team would not have found otherwise, and do those leads convert at a higher rate than generic outreach?

## Business Model and Pricing

No pricing is disclosed publicly. The most plausible model (inference) is a SaaS subscription priced by the number of signals monitored, the size of the ICP defined, or the number of seats accessing the feed. A usage-based component priced per signal surfaced or per person identified is also plausible given the nature of value delivery. Data enrichment companies in adjacent spaces such as Clay and Apollo typically charge on a per-record or credit basis, which is a model Autumn might adopt for the contact intelligence component.

## Competitive Landscape

The primary competitive reference points are Clay (data enrichment and outreach automation, which aggregates many of the same data sources but is orchestration-layer rather than signal-monitoring-layer), Common Room (community-led growth signals, strong for PLG companies, less relevant for outbound motions), Keyplay (ICP definition and account scoring), and Bombora or G2 (intent data, company-level, lagged). No existing tool cleanly combines real-time individual-level signal monitoring across heterogeneous public data sources with an ICP-filtered feed.

The risk is that Clay, which already integrates dozens of data sources, adds a signal monitoring and alerting layer that approximates Autumn's function. Clay has significant distribution and developer mindshare in the GTM tooling community, making it a formidable competitive threat. The defense would need to be the depth and freshness of Autumn's proprietary index, which Clay as a data aggregation layer does not build directly.

## Expansion Path

The GTM signal intelligence product is the wedge, but the larger vision — a comprehensive index of every professional person on the public internet — has applications well beyond sales. Expert sourcing, fraud and due diligence, academic and journalism research, and talent intelligence are all adjacent use cases that the same underlying index could power. The expansion path is to deepen the index, then license or sell access to the index across multiple verticals under different front-end products.

## What Is Missing from Public Data

The exact set of data sources currently indexed is not disclosed. No information about the current size of the person index, signal processing latency, or coverage breadth is available. No customer names, revenue, or conversion metrics are disclosed. The technical architecture for deduplicating professional identities across multiple public sources is not described. The specific technical backgrounds of both founders relevant to building a web-scale indexing system are not detailed in public bios.

## Founder Interview Questions

1. How many unique professional identities are currently in your index, and across how many distinct public data sources do you track signal?
2. Walk me through the signal latency from a prospect publishing a LinkedIn post to that signal appearing in a customer's feed — what is the current p99 latency and what is the target?
3. Who are your first three paying customers, what are they paying, and what specific signal type drove their initial conversion?
4. The identity resolution problem — connecting a person's GitHub profile, LinkedIn, Twitter, and blog — is technically hard. How do you approach this and what is your current accuracy rate?
5. Clay is the obvious competitive threat because it aggregates many of the same data sources. How does Autumn win against a team that routes through Clay?
6. GDPR and CCPA create real constraints on building a person-intelligence index for European and California residents. How do you think about regulatory risk?
7. What is the signal type that has the highest predictive power for conversion, based on your data so far?
8. Your tagline is "stalk your prospects at scale." How do customers react to that framing, and has it created any pushback from compliance-sensitive buyers?
9. Beyond GTM, what adjacent use case for your person index are you most excited about?
10. What is the largest technical bottleneck in scaling the index — crawling speed, deduplication accuracy, or LLM processing cost?
