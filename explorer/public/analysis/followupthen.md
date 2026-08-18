# Investment Memo: FollowUpThen

**YC Batch:** S17 | **Founded:** 2010 | **Location:** San Francisco, CA | **Team:** 1 | **Status:** Active
**Founders:** Reilly Sweetland (solo)
**Website:** followupthen.com

---

## 1. Industry Reality and Underlying Pain

Email is the dominant communication medium for professional work, and it has a fundamental design flaw: it is optimized for receiving and responding, not for managing the future. A message arrives, a task is embedded in it, and if it is not acted on immediately, it competes with every subsequent message for attention. The result is that email inboxes function not as to-do lists — which they effectively become — but as poor ones: unordered, lacking due dates, and growing faster than items are resolved.

The specific pain FollowUpThen addresses is the follow-up failure problem. You send an email to a prospect, a colleague, or a contractor. You expect a response by Thursday. Thursday passes. You meant to follow up on Friday, but twelve other emails arrived and the thread was pushed below the fold. You remember on Sunday evening, which is the wrong time to follow up. The prospect feels forgotten; the contractor goes silent; the deal slips.

This pattern — the failure to follow up at the right time — is the primary operational failure in sales, relationship management, and professional coordination. It is not a shortage of intent; it is a shortage of memory and attention at the right moment.

The secondary pain is inbox overwhelm from premature information. An email arrives confirming a meeting three weeks from now. It clutters the inbox until the meeting date, when it becomes relevant. The information arrived at the wrong time — neither when it is actionable nor when it needs to be reviewed. Managing this ambient noise is a cognitive tax on professional attention.

FollowUpThen's framing is precise: the goal is to create "productive moments" — moments when you have exactly what you need at exactly the right time to get something done.

---

## 2. Why This Problem Deserves a Company Now

The more interesting question for FollowUpThen is not why now — the product launched in 2010 and has been serving hundreds of thousands of users for 15+ years. It is why this company is still relevant and deserving of continued investment attention.

The answer is that email has proven to be more durable as a professional communication standard than anyone predicted in 2010. Every few years, a new generation of productivity tools promises to replace email (Slack, Teams, Notion). None have. Email remains the universal interoperability layer for professional communication precisely because it requires no shared platform between parties. Slack is only useful if both parties are on Slack; email always works.

The result is that a tool designed around email — not fighting it or replacing it — has a structural durability advantage. FollowUpThen's model of injecting reminders into the email workflow rather than asking users to adopt a new system or change their behavior is a product philosophy that ages well.

For a current investment decision, the relevant timing question is: what changes in the next 3-5 years that makes FollowUpThen larger or more valuable? The emerging answer is AI. A tool with 30M follow-up events processed, 15+ years of data on what times and follow-up patterns correlate with productive outcomes, and a simple email-based interface is exceptionally well-positioned to layer intelligent automation on top: automatically suggesting follow-up timing based on recipient behavior patterns, drafting follow-up email content, or escalating based on thread outcome.

---

## 3. What Customers Did Before

Professionals attempting to solve the follow-up problem before FollowUpThen used several inadequate alternatives:

**Calendar reminders.** Creating a calendar event to follow up with someone is effective if done consistently, but requires context-switching to the calendar application and does not preserve the email thread content. A calendar reminder that says "Follow up with John" on Friday is useless if you cannot remember what the email said.

**Flagging and starring emails.** Both Gmail and Outlook offer starring and flagging mechanisms. These mark an email as important but provide no time-based triggering. A starred email buries itself as new mail arrives; it does not resurface at the right moment.

**Task managers.** Todoist, Asana, Things, and similar apps can hold follow-up tasks but require switching context from the email client to enter the task and back to the email client to execute on it. For follow-ups that are email-triggered and email-resolved, a separate application creates friction that most people do not sustain.

**Boomerang for Gmail.** The closest direct predecessor and ongoing competitor. Boomerang allows Gmail users to "boomerang" an email back to the inbox at a specified time. It requires a browser extension, connects to the inbox, and has a UI layer on top of Gmail. It is more heavyweight than FollowUpThen's approach.

**Native Gmail/Outlook Snooze.** Both major email clients have added native snooze functionality in recent years, which is partly a market validation for FollowUpThen's thesis. However, snooze is email-client-specific and does not support the BCC delegation use case.

**Nothing.** The most common outcome. Most professionals simply forget to follow up, accept the consequences, and continue.

## 4. Product Mechanics

FollowUpThen operates on a principle of radical simplicity: the entire interface is an email address.

The core mechanic is one-directional: send or BCC an email to {time}@followupthen.com, and that email (with full thread content and context) is returned to your inbox at that time. The time specification is embedded in the email address itself:

- 1min@followupthen.com — returns in 1 minute
- 1hour@followupthen.com — returns in 1 hour
- tomorrow@followupthen.com — returns tomorrow
- 2weeks@followupthen.com — returns in 2 weeks
- january15@followupthen.com — returns on January 15
- everymonday@followupthen.com — returns every Monday on a recurring schedule

The address autocomplete feature in every email client handles the discoverability problem: once set up, typing "1w" in a BCC field immediately suggests 1week@followupthen.com — the entire scheduling operation is effectively a one-second intervention in a normal email composition.

The delegation use case — BCC-ing FollowUpThen in an email sent to someone else — triggers a follow-up reminder if that person does not respond by the specified time. This transforms FollowUpThen from a personal reminder tool into a delegation and accountability tool.

Beyond the simple time formats, FollowUpThen supports advanced syntax for complex scheduling: recurring follow-ups with specific end dates, contextual reminders, and conditional logic. The simplicity of the basic case coexists with significant depth for power users who manage complex multi-party coordination workflows.

The system requires no inbox connection — a privacy-first design decision that differentiates FollowUpThen from competitors that require OAuth access to read your inbox. The email thread content is preserved because FollowUpThen receives the full email, not a reference to it.

Additional features include: cancellation of follow-ups from the same thread (if a response arrives, you can cancel the pending reminder), calendar view for managing upcoming follow-ups, and account management at web-based dashboard.

---

## 5. Key Wedge and Differentiation

FollowUpThen's primary wedge is simplicity that approaches zero friction.

The email-address-as-interface design means there is no new application to learn, no dashboard to visit, no context switch to execute. Follow-ups happen in the tool that professionals already use for the related work. The addition of a BCC address to an email in progress takes one second and preserves full context.

This zero-installation, zero-inbox-access design also eliminates the primary adoption objection for competing tools: security-conscious professionals and enterprise IT teams are unwilling to grant inbox access to third-party applications. FollowUpThen requires no such access — it receives email forwarded to it and sends email back. This means it works for any email platform (Gmail, Outlook, Apple Mail, any corporate email system) without requiring platform-specific integration.

The longevity of the product — 15+ years, 30M follow-ups processed, hundreds of thousands of users — is itself a differentiator. It signals product-market fit that has survived multiple technology cycles, multiple email platform changes, and the introduction of native snooze features by email clients.

The advanced syntax for power users creates a "hard to outgrow" dynamic that the product self-describes. Simple tools that have depth for complex use cases retain both novice and expert users without segmenting the market.

---

## 6. Customer Profile

FollowUpThen's user base appears to be predominantly individual knowledge workers and professionals who live in email:

**Sales professionals.** Following up with prospects is the literal definition of the job. FollowUpThen automates the memory function of follow-up timing, letting salespeople focus on the quality of the interaction rather than the logistics of when to reach out.

**Managers and executives.** Delegating tasks via email and ensuring accountability — using the BCC follow-up feature — is a powerful use case for people who manage through email rather than dedicated project management tools.

**Relationship-driven professionals.** Lawyers, accountants, consultants, recruiters, and anyone whose business depends on maintaining relationships across long time horizons use FollowUpThen to ensure they resurface at the right moment.

**Productivity enthusiasts.** The GTD (Getting Things Done) community and inbox-zero practitioners find FollowUpThen's model philosophically aligned: process every email to zero by either acting on it immediately or forwarding it to a future moment.

The testimonials on the site — a managing principal at a global real estate firm, an author and investor, a professor, a keynote speaker — suggest a diverse professional user base united by heavy email use rather than a specific industry vertical.

---

## 7. Business Model and Pricing

FollowUpThen's pricing model is not fully disclosed on its public website, but the product operates on a freemium structure. There is a free tier with basic functionality and a paid tier ("Start").

The email-as-interface model creates natural pricing leverage: the volume of follow-ups processed scales with user activity, and power users have far higher activity than casual users. A per-follow-up or per-volume pricing model would align revenue with the heaviest and most valuable users.

Given the company is a single-founder business that has been operating since 2010 without disclosed external funding, the economics must be sustainable on a relatively small team. This suggests either a subscription model generating sufficient recurring revenue to support the infrastructure and founder salary, or a freemium model with a high enough conversion rate on a meaningfully-priced paid tier.

The infrastructure costs are modest: email relay, storage, and scheduling logic do not require significant compute resources. The marginal cost of serving an additional follow-up is near zero, which implies strong gross margins on any paid revenue.

## 8. Competitive Landscape

**Boomerang for Gmail/Outlook.** The most direct competitor. Boomerang's differentiating features include response tracking (did the recipient open your email?), inbox pause, and AI-powered email writing suggestions. Boomerang requires inbox access and is Gmail/Outlook-specific. FollowUpThen's advantages are simplicity, email-client agnosticism, and no inbox access requirement.

**Native email snooze.** Gmail and Outlook both added snooze functionality in 2018-2019. This validated FollowUpThen's thesis and partially addressed the casual use case (snooze this thread until next Friday), but does not address the BCC delegation use case, cross-client consistency, or advanced scheduling syntax.

**Mixmax, Superhuman, Front.** These are power-user email clients or email enhancement platforms that include follow-up and reminder features. They serve a similar user but require adopting an entirely new email workflow rather than augmenting the existing one.

**Streak, HubSpot Sales, Outreach.io.** CRM-integrated follow-up tools for sales teams. These are more powerful for pure sales use cases but are significantly more complex and expensive, and they do not serve the individual professional doing personal follow-up.

**Followup.cc.** A direct competitor in the email-based reminder space with similar mechanics. Less visible market presence than FollowUpThen.

FollowUpThen's competitive durability comes from switching cost (15 years of user habit formation), simplicity (no competing tool is simpler), and no-inbox-access design (which increasingly matters as privacy awareness grows).

---

## 9. Expansion Path

The most compelling expansion vector for FollowUpThen is AI integration layered onto the existing email-based infrastructure.

**Intelligent timing recommendations.** With 30M+ historical follow-ups, FollowUpThen has a dataset of which timing patterns correlate with responses, successful outcomes, and productive interactions. An AI layer could suggest optimal follow-up timing rather than requiring users to specify it.

**AI-drafted follow-up content.** When a follow-up reminder fires, it could include a pre-drafted follow-up email based on the context of the original thread. The user reviews and sends rather than composing from scratch.

**Team and enterprise features.** FollowUpThen has operated as a purely individual tool. An enterprise tier with team-level visibility into delegated follow-ups, reporting on response rates, and integration with CRM systems would access a segment with significantly higher willingness to pay.

**Analytics and insights.** A dashboard showing follow-up patterns, response rates by timing, and team productivity trends would create value for managers and sales leaders who currently have no visibility into follow-up behavior.

The challenge for expansion is that FollowUpThen's core identity is radical simplicity — any expansion that adds complexity risks degrading the product's primary value.

---

## 10. What Is Missing from Public Data

As a bootstrapped, solo-founder business with no public financial reporting, most operating metrics are invisible:

- Revenue: Whether the business generates $100K ARR or $1M ARR is completely unknown. Given 15+ years of operation and hundreds of thousands of users, there is plausibly meaningful recurring revenue, but the scale cannot be assessed.
- Growth trajectory: Is the active user base growing, flat, or declining? The introduction of native email snooze by Gmail and Outlook in 2018-2019 was a potential market-shrinkage event. Whether FollowUpThen grew through it or was affected by it is not disclosed.
- Conversion rate: What percentage of registered users convert to paid plans, and what is the average revenue per paying user?
- Churn: What is the annual churn rate? Given the product's simplicity and the switching cost of broken habits, it should be low — but this is not confirmed.
- AI roadmap: Does the founder have a specific plan to integrate AI capabilities, and is there investment or partnership in place to execute on it?
- Founder succession and scale: A single-founder business with no disclosed employees is a key-person risk.

---

## 11. Founder Interview Questions

1. FollowUpThen has been running since 2010 — 15+ years — as a solo-founder business. What does the revenue and user growth curve look like over that period, and specifically, what happened to acquisition and retention when Gmail and Outlook added native snooze in 2018-2019?

2. You describe hundreds of thousands of productive users and 30M follow-ups processed. What fraction of registered users are active in any given month, and what does the conversion funnel look like from free to paid?

3. The product's core strength is zero friction — no inbox access, email-address-as-interface. What have you found happens to conversion when you try to add features or capabilities that require more setup or more ongoing engagement from users?

4. With 30M historical follow-ups, you have a dataset that most productivity companies would envy. Have you analyzed what timing patterns correlate with follow-up success, and how do you think about building an AI recommendation layer on top of the existing product?

5. The team size is listed as 1. How do you handle infrastructure reliability, customer support, and product development as a single person, and what would need to be true for you to bring on additional team members?

6. Boomerang has raised venture funding and added significant features (AI email assistance, response tracking, inbox pause). Have you seen Boomerang win deals that you were previously winning, and if so, on what dimension?

7. Enterprise professionals — especially salespeople — are natural heavy users of follow-up tools. Have you seen organic adoption within enterprise organizations, and have you explored whether a team or enterprise tier with shared visibility and reporting would be valued?

8. The BCC delegation use case — using FollowUpThen to track whether a delegated task gets done — is a genuinely valuable feature for managers. What percentage of your active users use BCC delegation versus simple personal reminder, and does one use case drive more retention than the other?

9. What is the single biggest thing you could build or change that you believe would meaningfully expand the total addressable market for FollowUpThen beyond its current user archetype?

10. You previously founded Internet Simplicity, which was acquired, and built software for companies like Netflix and Mozilla. How does that background inform how you think about whether FollowUpThen remains a lifestyle business or whether there is a venture-scale path from here?
