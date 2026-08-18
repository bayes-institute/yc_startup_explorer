# Trellus -- VC Investment Memo

**Batch:** W22 | **Stage:** Active | **Team:** 3 | **Location:** New York City
**Tagline:** Real-time sales coach for SDRs
**Website:** https://www.trellus.ai

---

## 1. Industry Reality and Underlying Pain

Sales development represents one of the highest-volume, highest-churn functions in B2B companies. SDRs are expected to make 50-100 cold calls per day, yet conversion rates from dial to meaningful conversation hover at 3-8%. Reps spend most of their time listening to voicemail, dialing, and waiting--not actually talking to prospects. When they do connect, they frequently lack real-time support to handle objections, set next steps, or maintain call quality under pressure.

Traditional solutions bifurcate the problem: dialers (Orum, Nooks, Kixie) improve call volume by parallel-dialing multiple lines simultaneously, while conversation intelligence tools (Gong, Chorus, Salesloft Conversations) analyze calls after they end. Nothing closes the gap between "dial faster" and "talk better" in real time, inside the tools reps already use. The average SDR takes 3-6 months to achieve quota largely because coaching is intermittent, asynchronous, and divorced from the moment of performance.

The LinkedIn dimension compounds the problem: modern SDR outreach blends phone outreach with LinkedIn messaging, but managing Sales Navigator conversations alongside phone work in separate tools creates constant context-switching that reduces both volume and quality.

---

## 2. Why This Problem Deserves a Company Now

The rise of large language models that can analyze live audio and generate coaching prompts with sub-second latency makes real-time in-call coaching technically viable for the first time. Simultaneously, the cold calling market is getting harder: answer rates have declined as spam filtering improves, making each connected conversation more valuable. The emergence of parallel dialers (Orum, Nooks) has raised the baseline dial volume per rep, creating a market of reps who are already calling faster and now need to convert better.

The browser extension delivery model means Trellus can deploy without enterprise IT approval, enabling bottom-up adoption inside teams already using Salesloft, Outreach, HubSpot, or Apollo. This removes the procurement friction that has historically slowed sales productivity tool adoption and allows individual reps to trial the product before advocating for team-wide adoption.

---

## 3. What Customers Did Before

Sales teams relied on call recording and post-call review (Gong, Chorus, Salesloft Conversations) for coaching, but this is asynchronous--a manager reviews calls once a week, provides feedback, and the rep makes the same mistake 50 times before hearing about it. Standalone parallel dialers (Orum at roughly $100-150 per user per month, Nooks at roughly $120 per user per month) improved volume but required reps to switch out of their SEP into a separate tool, breaking workflow context.

Sales managers would sometimes listen to live calls and type suggestions in Slack--manual, unscalable real-time coaching. New reps took 3-6 months to achieve quota in part because coaching was intermittent and lagged. No tool provided real-time guidance inside the existing workflow at a price point accessible to SMB and mid-market sales teams.

---

## 4. Product Mechanics

Trellus is a Chrome extension that embeds directly inside major sales engagement platforms (Salesloft, Outreach, HubSpot, Apollo, Clay, Attio, Amplemarket, Lemlist, Google Sheets, GoHighLevel, ViciDial). When a rep places a call within their SEP, Trellus activates three layers simultaneously.

First, a parallel or power dialer that dials up to 5 lines simultaneously, automating voicemail drops and live transfer upon answer--matching the core capability of standalone dialers like Orum and Nooks without requiring a tool switch. Second, a real-time AI coaching overlay that listens to the conversation and surfaces prompts based on what is happening: pause when talking too much, set next steps when closing without a commitment, ask current state when encountering objections. Prompts are drawn from proprietary models that learn behaviors from top-performing sales reps and can be customized by the user for specific objection handlers. Third, call analytics that score conversations and track behavioral metrics across the team.

Additional product surface includes a LinkedIn inbox manager (consolidating LinkedIn and Sales Navigator messages with snippets and keyboard shortcuts), a virtual sales floor for remote teams, voice agents for AI-powered prospect practice simulations, and inbound call deflection handling.

---

## 5. Key Wedge and Differentiation

The primary wedge is being 5x cheaper than Nooks and Orum (pricing at roughly $35 per user per month vs $100-150) while embedding inside the existing SEP rather than requiring a tool switch. This dramatically lowers the friction to adoption and eliminates the workflow context switching that standalone dialers impose.

The AI coaching layer--delivered in-call rather than post-call--is the longer-term differentiation: it moves coaching from a lagging indicator to a real-time intervention. Post-call tools tell a rep they talked too much after the call is already lost; Trellus tells them to pause while the prospect is still on the line. The Chrome extension delivery model enables viral adoption within sales teams without requiring IT procurement cycles, and the pricing point makes it accessible to individual contributors who can expense it without manager approval.

---

## 6. Customer Profile

Primary customers are B2B SaaS companies with SDR teams using modern SEPs, particularly companies with high outbound motion and 5-50 SDR seats. The product also serves high-volume outbound call centers (ViciDial users) for more traditional sales organizations.

Given the pricing at $35-150 per user per month, the ICP skews toward SMB and mid-market companies where per-rep ROI is immediately visible and procurement decisions can be made at the VP of Sales level without legal review. The bottom-up adoption model suggests individual reps often trial the product and then advocate for team-wide adoption, inverting the typical enterprise sales motion.

---

## 7. Business Model and Pricing

Three published tiers: Power (parallel dialing capability), Parallel (similar tier at a slightly different list price reflecting active repricing), and Business (custom pricing for teams needing volume, admin dashboards, and compliance features). Pricing is in the $35 per user per month range for the core tiers, positioning Trellus as the lowest-cost parallel dialer on the market.

The pricing strategy uses the dialer as a low-friction acquisition channel to upsell the AI coaching, analytics, voice agent, and LinkedIn inbox management capabilities. Revenue is pure subscription SaaS with no per-minute telephony margin since calls route through the existing SEP VOIP infrastructure. The Chrome extension distribution model keeps customer acquisition costs low relative to enterprise sales motions.

---

## 8. Competitive Landscape

Parallel dialers: Orum (reportedly over $100M ARR, raised $50M+), Nooks (raised $43M), Kixie. Real-time coaching: Balto, Abstrakt (both focused on contact center and support rather than SDR outbound). Conversation intelligence: Gong (unicorn), Chorus (acquired by ZoomInfo). AI-native full-stack: Apollo has added calling features, Salesloft and Outreach are both adding AI capabilities.

The core risk is that Outreach, Salesloft, or Apollo adds a native parallel dialer and real-time coaching, making the Chrome extension redundant. Each platform has distribution advantage and existing customer relationships. The counter-argument is that platform-native features are typically shallower than point solutions and that the W22 vintage has allowed genuine product depth to develop over multiple years.

At 3 people and W22 vintage, the company is likely still sub-$5M ARR given team size, which raises questions about growth trajectory relative to time elapsed since the batch.

---

## 9. Expansion Path

The natural expansion is vertical into inbound handling (voice agents for SDR teams to deflect inbound leads to bots while live agents focus on hot accounts), then into outbound AI agents that make calls autonomously without human reps on the line.

The LinkedIn inbox management product is a separate wedge to capture the LinkedIn-based sales motion alongside the phone-based one. Long-term, Trellus could become the full rep productivity platform: dialer plus coaching plus LinkedIn plus analytics plus AI agent, competing with Salesloft and Outreach as an integrated suite rather than being a plugin to them. International expansion is relatively straightforward given the Chrome extension delivery model and the universality of the SDR function in B2B sales organizations globally.

---

## 10. What Is Missing from Public Data

Revenue and customer count are not disclosed. The team has remained at 3 people despite being a 2022 batch company--this is either a sign of capital efficiency or a red flag about growth momentum and ability to attract engineering talent. The product has been through significant pivots (real-time coaching to parallel dialer to multiple platform integrations), which may reflect product-market fit iteration rather than clear signal.

No customer testimonials with specific conversion rate metrics are publicly visible. The distinction between the coaching product efficacy (does real-time prompting actually improve conversion?) and the dialer efficacy (does parallel dialing increase connected conversations?) has not been publicly validated with controlled data.

---

## 11. Founder Interview Questions

1. What is your current ARR and month-over-month growth rate, and what percentage of customers are using real-time AI coaching versus just the parallel dialer?

2. You have remained a 3-person team since W22--is this by design for capital efficiency, or has fundraising been a challenge, and what does the team need to look like to hit the next revenue inflection point?

3. The pricing is dramatically lower than Orum and Nooks--what is your gross margin per customer, and is the parallel dialer profitable as a standalone product at $35 per month per user?

4. What is the churn differential between customers using real-time AI coaching versus customers using only the dialer, and what does that tell you about where the defensible value lies?

5. Outreach, Salesloft, and Apollo are all building native AI calling features--how do you plan to stay differentiated when your wedge of SEP-embedded dialing is replicated by the platforms themselves?

6. What is the conversion rate improvement your customers actually see from real-time coaching, and do you have statistically controlled data that isolates the coaching effect from other variables?

7. How do you handle the phone number health problem (spam flagging) at scale for parallel dialers, and is this a meaningful source of customer churn or onboarding friction?

8. The virtual sales floor and LinkedIn inbox management products feel like separate bets from the core dialer and coaching product--are these being built because customers asked for them or because dialer growth has plateaued?

9. What does your ideal Series A look like in terms of use of proceeds, and is there a path to profitability on the current revenue base without raising additional capital?

10. Your FAQ mentions proprietary models that learn behaviors from top-performing reps--how many behavioral patterns have been encoded, how do you handle industry-specific or product-specific objections, and what does model retraining look like as you accumulate more call data?
