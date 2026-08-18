# Roame - Investment Memo

**Company:** Roame
**Batch:** S23 (Summer 2023)
**Stage:** Early growth (2 founders, 3 open job postings)
**Location:** San Francisco, CA
**Tagline:** Flight search engine using credit card points and miles
**Website:** https://roame.travel/

---

## 1. Industry Reality and Underlying Pain

The credit card rewards industry has created one of the most valuable and systematically underutilized asset classes for American consumers. Approximately 75% of US adults carry at least one rewards credit card, and collectively Americans hold over 30 trillion unredeemed points and miles -- equivalent to hundreds of billions of dollars in notional travel value. Yet the average consumer redeems their points for cash back, statement credits, or gift cards at roughly 0.5-1 cent per point, when the same points deployed correctly on premium international award travel can yield 5-15 cents per point of value.

The gap between what points are worth and what consumers extract from them exists because the redemption system is deliberately opaque and technically hostile. Airlines operate complex award inventory systems where seat availability changes in real time. Award pricing is not linear -- the same route can cost 30,000 or 150,000 miles depending on the cabin, the day, the booking window, and which of dozens of transfer partners the consumer uses. Transfer partners have different point currencies, different transfer ratios, different fees, and different routing rules. Understanding which combination maximizes value for any given trip requires knowledge that most consumers do not have and time they are not willing to spend.

This knowledge is currently held by a small community of travel hackers -- predominantly male, high-income, time-rich enthusiasts who spend hundreds of hours per year mastering the system. Everyone else leaves significant value on the table.

---

## 2. Why This Problem Deserves a Company Now

The point search problem is simultaneously a data aggregation problem and an optimization problem. Real-time award inventory is fragmented across hundreds of airline systems, alliance redemption engines, and partner booking portals. No consumer-facing search tool has historically been able to aggregate this inventory comprehensively in real time -- the data is not available through public APIs, and accessing it at scale requires sophisticated scraping infrastructure.

What has changed is the feasibility of the data acquisition layer. Browser automation, cloud infrastructure for running thousands of simultaneous search instances, and improved data engineering tooling have made it possible to build a real-time aggregation layer that was not economically viable five years ago. The analogy is Google Flights: before Google built Flights, consumers had to search each airline individually; Google's infrastructure investment created a unified search experience that unlocked enormous consumer value. Roame's thesis is the same applied to award travel.

The additional AI layer creates an opportunity beyond simple aggregation: personalized recommendations based on a consumer's specific point portfolio, travel preferences, and flexibility, delivered proactively as alert-style insights rather than requiring the consumer to execute searches themselves.

---

## 3. What Customers Did Before

Before Roame, travelers seeking to maximize award redemptions had three options, each deeply flawed. First, airline loyalty program websites: most airlines provide search tools on their own websites, but they show only their own inventory and do not reveal the transfer partner optimization layer. A Chase Ultimate Rewards user has to manually search United, Hyatt, British Airways, Singapore, and a dozen other partners separately -- a multi-hour research process for a single trip. Second, travel hacking communities: forums like FlyerTalk and Reddit r/churning, newsletters like The Points Guy and One Mile at a Time have extensive expert knowledge, but consuming this knowledge requires significant time investment and is not personalized to the consumer's specific point holdings and travel intent. Third, paid search tools: ExpertFlyer ($10/month) provides seat availability data for sophisticated users, but still requires the user to understand the award ecosystem well enough to know what to search for.

None of these alternatives provides what Roame aspires to: a Google Flights-equivalent experience that handles the complexity automatically and delivers a personalized result in seconds.

---

## 4. Product Mechanics

Roame is a search engine that accepts a user's point balances (across multiple loyalty programs and credit card currencies), a destination, and travel dates, and returns ranked award flight options with calculated value across the user's specific currency holdings and available transfer paths. The product covers nearly 200 airlines, suggesting broad inventory coverage.

Beyond one-time search, Roame offers: (1) award flight alerts -- push notifications when award availability opens on desired routes; (2) hotel award search -- extending the search beyond flights to hotel redemptions; (3) a daily email digest of top award flight deals, which is a content acquisition and retention mechanism for less active users; and (4) data plans with position insights and additional features for power users.

The technical complexity is in the data layer: maintaining real-time or near-real-time award availability across hundreds of airline programs, each with its own booking rules, partner inventory systems, and availability logic, is a significant ongoing engineering challenge.

---

## 5. Key Wedge and Differentiation

The key wedge is breadth of coverage combined with the transfer optimization layer. Existing tools cover parts of the award ecosystem; Roame's differentiation claim is comprehensive coverage across all programs with automatic routing through transfer partners. A consumer with 80,000 Chase Ultimate Rewards points and a desire to fly to Tokyo in business class gets the complete option set -- ranked by value, presented without requiring the consumer to understand any of the underlying mechanics.

The alert product is particularly valuable: award availability is ephemeral and unpredictable. A consumer who sets a route alert and receives a notification when a saver award opens has a dramatically better chance of capturing the highest-value redemption than one who relies on manual searches.

The founding team's credentials are directly relevant. Tim Qin (CEO) managed billions of dollars in internet travel and financial services investments at UBS Asset Management, Fidelity, and AMG -- he understands the market structure from the institutional side and has the network to build partnerships. He also has an engineering background (Lockheed Martin) and an HBS MBA. Zi Liu (CTO) ran Airbnb's encryption and cryptographic infrastructure at scale -- directly applicable to the data pipeline and user financial data handling that Roame requires.

---

## 6. Customer Profile

The primary user is a points-aware consumer who knows they have rewards they are not fully leveraging and is motivated to improve their redemptions, but does not have the expertise or time to master the system independently. This is a large and growing population: credit card marketing has dramatically increased awareness of points-and-miles programs, creating a cohort of users collecting points but not optimizing redemptions.

The power user cohort -- frequent travelers, travel hackers, those with large accumulated balances -- is smaller but willing to pay for premium data plan access and alerts. Distribution is primarily organic: word-of-mouth within the travel hacking community, SEO for travel award-related queries, and the daily email digest as a retention and word-of-mouth vehicle.

---

## 7. Business Model and Pricing

Roame operates on a freemium consumer model. Free tier provides basic search and alert functionality -- driving user acquisition at scale. Paid data plans offer additional features (position insights, more alerts, more search volume, hotel data access). The website explicitly mentions "buy travel data plans on the web."

At scale, the business model can layer in affiliate revenue: referrals to travel booking portals or credit card applications when users are choosing which card to open to maximize a specific point currency. The travel credit card ecosystem is one of the most valuable affiliate categories in consumer finance, with referral bonuses of $50-$300 per credit card application. A consumer who discovers through Roame that they need a specific airline mile currency to book their dream trip is a high-intent prospect for the relevant credit card -- and Roame has insight into exactly which card they should apply for.

B2B data licensing to financial institutions, airline loyalty programs, or credit card issuers who want insights into award redemption patterns is a further revenue diversification opportunity.

---

## 8. Competitive Landscape

**Award search tools:** ExpertFlyer (professional grade, limited UX), AwardHacker, Point.me (closest direct competitor, backed by institutional funding), Awayz. Point.me has built a similar comprehensive search experience and has been growing coverage and feature set. This is the primary direct competitive threat.

**Airline loyalty program tools:** Each airline's own award booking engine shows only their inventory. Not a substitute for multi-program search.

**Travel aggregators:** Google Flights, Kayak, Expedia. These do not handle award redemptions at all -- they only show cash prices. This is a deliberate white space Roame occupies.

**Content and community:** The Points Guy, One Mile at a Time, FlyerTalk. Information resources rather than search tools, but they capture significant consumer attention and affiliate revenue in the travel hacking ecosystem.

The competitive dynamics are complex because data access is the primary moat. Whoever builds the most comprehensive, freshest award availability data pipeline has a structural advantage.

---

## 9. Expansion Path

The natural expansion sequence: (1) deepen airline coverage toward full completeness across all commercially relevant programs; (2) expand hotel coverage to full parity with flight coverage, creating a one-stop award trip planning experience; (3) add car and cruise redemption search; (4) build the portfolio management layer -- helping users understand not just what to redeem but what cards to hold, what spending to route where, and when to transfer points in anticipation of upcoming trips.

The portfolio management and card recommendation layer is the highest-value expansion because it extends Roame's value proposition from the moment of redemption back to the moment of acquisition. A user who trusts Roame's search engine is a natural recipient for card recommendations that maximize the value of future travel spend -- and that recommendation carries significant affiliate economics.

The data business expansion -- licensing award availability data to financial institutions, travel agencies, and loyalty program consultants -- is a B2B revenue diversification opportunity that does not require additional product investment in the consumer surface.

---

## 10. What Is Missing from Public Data

Critical unknowns: (1) search coverage depth -- "nearly 200 airlines" is a headline claim, but what percentage of award seats are actually accessible through Roame's data versus missing due to inventory gaps or data staleness?; (2) user metrics -- freemium works only if the free tier generates large enough top-of-funnel to convert a profitable paid cohort; conversion rates, LTV, and churn are invisible from public data; (3) data acquisition costs -- building and maintaining award availability data across 200+ airline programs requires ongoing compute investment; (4) competitive differentiation from Point.me -- Point.me is the most direct comparable and has been building for longer; (5) whether Roame has pursued credit card affiliate agreements and at what commission rates.

---

## 11. Founder Interview Questions

1. What is Roame's current search coverage, and what percentage of commercially relevant award inventory is accessible through your data pipeline? Are there major programs (Amex Membership Rewards, Chase Ultimate Rewards partners, Delta SkyMiles) where your coverage is incomplete, and what is the timeline to close those gaps?

2. Point.me has been building a similar product for longer and has institutional backing. What do you believe Roame does materially better than Point.me today, and where do you see the competitive differentiation widening over the next 12 months?

3. What are your current user metrics -- registered users, monthly actives, free-to-paid conversion rate, and monthly recurring revenue from subscriptions? Has the growth trajectory been consistent or have there been inflection points?

4. The award search data pipeline is technically complex and expensive to maintain. What is your monthly infrastructure cost today, and how does that cost scale with user growth and coverage expansion?

5. Credit card affiliate marketing is potentially a large revenue stream for a business with your user base and intent signal. Have you pursued affiliate agreements with card issuers, and if so, what are the economics? If not, what has prevented you from pursuing it?

6. Tim's background in institutional investment in internet travel is highly relevant for understanding market structure and building partnerships. How has that network been activated in building Roame -- have you secured any strategic relationships with airlines, loyalty programs, or card issuers?

7. Award availability is ephemeral -- a seat can disappear within minutes of appearing. What is the data freshness across your coverage set, and how do you handle user experience failures when a user clicks on an alert and finds the seat is already gone?

8. You have hotel award search now in addition to flights. How has adding hotels changed engagement metrics -- are users who search both flights and hotels more retained and more likely to upgrade than flight-only users?

9. The travel hacking community is a natural early adopter base, but it is finite and specific. What is your strategy for reaching mainstream consumers who know they have points they are not using but are not engaged with travel hacking content?

10. Zi ran Airbnb's encryption infrastructure for high-stakes financial data. How are you thinking about the security and privacy design of a product where users share their loyalty program credentials or point balances -- what is your threat model and what have you built to address it?
