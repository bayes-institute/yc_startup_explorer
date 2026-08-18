# Investment Memo: RowFlow

**Batch:** S25 | **Status:** Active | **Team:** 2 | **Location:** New York City, NY
**Founders:** Alec Olesky (quant trader, Virtu Financial; Hack VC; SWE, Meta; UPenn CS); Jack Bubes (Uber, Shef YC19, Faire YC17; Wharton Statistics and Operations)
**Website:** rowflow.ai | **YC Partner:** Harj Taggar

---

## 1. Industry Reality and Underlying Pain

Forms are the invisible infrastructure of business data collection. Every organization runs on structured information gathered from people: clients provide intake details, applicants submit credentials, employees complete compliance questionnaires, customers give feedback, vendors fill out onboarding paperwork. Typeform, Google Forms, Jotform, and SurveyMonkey collectively serve tens of millions of organizations. The form is such a fundamental business primitive that its dysfunction has been normalized.

The dysfunction is real and measurable. Form abandonment rates range from 50% to 80% for multi-step forms. Complex conditional logic (if the respondent selects LLC, show these five fields; if sole proprietor, show these three) makes forms difficult to maintain and creates brittle UX that breaks on edge cases. Data quality degrades as respondents skip optional fields, provide imprecise answers, or truncate responses because the field constraints force brevity. Forms are static -- they do not adapt to what a respondent just said, they do not follow up on incomplete submissions, and they do not clarify ambiguous responses.

The cost of these failures is direct: client intake forms with 60% completion rates mean 40% of potential clients never become billable. Compliance questionnaires with incomplete data require manual outreach to fill gaps. Survey data with garbage inputs requires manual cleaning before analysis. Teams have long accepted this cost because no scalable alternative existed for collecting structured information at volume.

---

## 2. Why This Problem Deserves a Company Now

Two capabilities matured simultaneously in 2023-2025 to make AI conversational form replacement viable at scale:

**LLM structured output reliability.** Modern LLMs with function calling and JSON mode can reliably extract structured data from natural conversation. A user saying "I started my business in March of last year, it's an LLC" can be parsed into {"entity_type": "LLC", "founding_date": "March 2024"} with high fidelity. Before GPT-4-class models, this extraction was unreliable enough to require human review. Now it is production-grade.

**Conversational channel ubiquity.** Text/SMS, Slack, and embedded chat are the primary communication interfaces for most knowledge workers and consumers in 2025. Meeting respondents in these channels -- rather than requiring them to click a link, open a browser, and navigate a form -- dramatically reduces friction. RowFlow multi-channel delivery (text, Slack, embedded chat) is possible today in ways that were not operationally practical three years ago.

The S25 founding is precisely timed: the capability existed to build this in 2023, the operational patterns are established in 2024, and the market education about AI conversations replacing forms is arriving in 2025. Early is valuable; RowFlow is not early.

---

## 3. What Customers Did Before

**Typeform:** Improved aesthetics and the one-question-at-a-time UX reduced friction relative to standard multi-field forms, but the underlying abandonment problem remained. Typeform estimates average completion rates of 57% -- meaning 43% of respondents who start do not finish. Conditional logic maintenance is still complex. The AI integration Typeform has added is primarily for form creation assistance, not for conducting the conversation itself.

**Scripted chatbots (Intercom, Drift, ManyChat):** These simulate conversation but follow pre-defined decision trees. Building a branching chatbot for client intake requires mapping every possible answer path in advance -- work that can take days for a moderately complex intake flow and breaks down on unexpected inputs.

**Manual email and phone intake:** The highest-fidelity approach -- a human asks questions, clarifies, follows up -- but the most expensive. Professional services firms (law firms, financial advisors, consultancies) routinely have staff whose primary job is intake. This is precisely the overhead RowFlow claims to cut in half.

**Google Forms:** Zero aesthetics, zero intelligence, high abandonment, constant manual data cleaning. Used because it is free and requires zero setup.

**Custom-built intake flows:** Companies with sufficient engineering resources build proprietary intake flows with custom validation and follow-up logic. The build cost is $50K-$200K+ in engineering time; maintenance is ongoing. Only accessible to organizations with engineering capacity.

---

## 4. Product Mechanics

RowFlow core capability is form-to-conversation conversion. An organization takes an existing form (or creates a new flow) and RowFlow generates an AI-powered conversational agent that conducts the interaction in place of the form.

The conversation runs across three channels: text/SMS (reaching respondents on their phones without requiring an app), Slack (meeting business users where they already work), and embedded chat widget (for web-based deployments). The channel flexibility is operationally significant -- different use cases have different optimal channels.

The AI agent guides the exchange, handles ambiguous or incomplete answers by asking clarifying follow-up questions, manages the conversation context across a multi-turn exchange, and returns clean structured data at the end. Automatic follow-up with non-respondents eliminates the manual reminder workflow that teams currently manage.

The instant conversion claim -- taking an existing form and converting it to a conversational flow -- is the GTM wedge. It reduces the switching cost to near-zero: the organization does not need to redesign its workflow, rethink its data requirements, or rebuild integrations. RowFlow layers on top of the existing process.

---

## 5. Key Wedge and Differentiation

**Zero-migration entry point.** The instant conversion of existing forms means prospects experience value without committing to a workflow redesign. This is a critical GTM advantage: the sales objection about needing to rebuild the intake process is preemptively removed. RowFlow slots in as a layer, not a replacement.

**Multi-channel delivery.** Most form tools require a link click. RowFlow meets respondents in text, Slack, or embedded chat -- the channels where they already communicate. This is structurally different from form-based alternatives and directly addresses the abandonment problem at the channel level, not just the UX level.

**Automatic follow-up.** The operational overhead of chasing non-respondents is a real cost that RowFlow customers currently absorb manually. Automating this removes a staff function, creating an ROI that is easy to calculate and immediately credible.

**Founder domain expertise.** Jack Bubes spent eight years at Uber, Shef (YC19), and Faire (YC17) building high-volume operational systems, standardizing messy onboarding flows, and leading human-in-the-loop ML programs. He has built exactly the systems RowFlow replaces. Alec Olesky brings quantitative rigor from Virtu Financial (one of the most analytically precise trading firms) and product engineering from Meta. The combination of operational depth and technical precision is unusual for a two-person S25 team.

Harj Taggar as YC partner brings product quality orientation and marketplace network effects experience (Triplebyte, early Airbnb) that is relevant to a B2B platform play.

---

## 6. Customer Profile

The best-fit customer has three characteristics: high form volume (100+ responses per month), high-value data per response (where form completion directly affects revenue or compliance), and existing forms they want to improve rather than rebuild.

**Primary verticals:**

Legal and professional services: Client intake is a direct revenue gate. A law firm where 40% of intake form starters abandon is losing 40% of potential clients at the first touchpoint. High response value, high abandonment, clear ROI.

Healthcare: Patient intake, pre-appointment questionnaires, consent forms. Text-based delivery is natural for patient outreach. HIPAA compliance is a prerequisite for this vertical.

Financial services: KYC (Know Your Customer) and AML compliance flows require structured information that today comes from PDFs and email attachments. Conversational collection dramatically improves data completeness.

HR and recruitment: Applicant screening, reference checks, onboarding paperwork. High volume, structured data requirements, Slack delivery is natural for internally-facing flows.

Marketplaces: Vendor and seller onboarding (directly analogous to Jack Bubes work at Faire). High volume, complex conditional logic, high abandonment, clear operations overhead.

---

## 7. Business Model and Pricing

RowFlow pricing is not publicly disclosed at launch, but the product structure suggests several viable models:

**Response-based pricing (most natural):** Charge per conversation completed, analogous to Typeform response-based tiers. This aligns cost with value -- organizations pay more when RowFlow drives more completions.

**Flow-based subscription:** Charge per active conversational flow per month, with tiers based on response volume limits. Predictable revenue, easy to budget, common in the form-builder category.

**Enterprise custom pricing:** For compliance-sensitive verticals (healthcare, financial services), enterprise contracts with data isolation, audit trails, and SLAs will command a significant premium over self-serve pricing.

The "cutting internal overhead in half" claim is the strongest ROI anchor -- if RowFlow eliminates one half-time staff role at $50K/year equivalent, the product is worth $25K/year to that customer at any reasonable payback threshold.

---

## 8. Competitive Landscape

**Form builders (Typeform, Jotform, Tally, Fillout):** These will add AI conversation features incrementally. Typeform AI is already present for form creation assistance; conversational response collection is the obvious next step. The risk is not that incumbents cannot build this -- they can -- but that they will be slow to cannibalize their own form product economics with a fundamentally different interaction model.

**Scripted chatbot platforms (Intercom, Drift, ManyChat):** These have distribution and brand recognition in conversational sales and support. They are not optimized for structured data collection and would require significant product rearchitecting to deliver RowFlow core value proposition.

**Conversica:** AI-powered conversation for sales and marketing follow-up, enterprise pricing ($50K+/year). Competes on the automated follow-up dimension but is focused on outbound sales, not structured data collection.

**Custom Twilio flows:** Technically sophisticated organizations build custom text-based intake flows on Twilio Programmable Messaging. RowFlow competes by eliminating the engineering cost of building and maintaining these flows.

The most important competitive dynamic is time: RowFlow needs to build customer density and vertical-specific depth before Typeform or a well-funded AI startup builds a credible conversational alternative.

---

## 9. Expansion Path

**Vertical compliance features:** Healthcare (HIPAA), financial services (SOC2, GLBA), and legal (privilege, confidentiality) require compliance features that become moats. Once RowFlow is certified for HIPAA, it becomes the default choice for healthcare intake.

**Outbound conversation.** The current product is inbound -- an organization sends a link or embeds a chat widget and waits for respondents to engage. Outbound RowFlow -- initiating conversations with identified individuals via text or Slack -- transforms the product from a passive collection tool to an active outreach system.

**Data enrichment layer.** The structured data collected through RowFlow conversations becomes the most accurate data the organization has about that respondent. Enriching this data with third-party sources (company data, professional profiles) at the point of collection creates a differentiated data asset.

**Analytics and conversation optimization.** A/B testing conversation flows for completion rates, drop-off analysis by question, response quality scoring -- the analytics layer transforms RowFlow from a collection tool into an optimization platform.

**Platform integration layer.** As RowFlow establishes itself in a vertical, becoming the conversational collection layer that CRMs, HRIS, and ATS platforms use for their own data gathering -- via API or native integration -- creates a platform play with compounding network effects.

---

## 10. What Is Missing from Public Data

- Customer count and any revenue figures -- S25 companies are pre-revenue or very early, but understanding initial traction is critical
- Quantified response rate improvements versus baseline -- the increases response rates claim is the core value proposition and requires evidence to be credible to buyers
- Specific LLM provider and structured output approach -- whether RowFlow uses a standard API or has built proprietary extraction logic affects both cost structure and quality control
- HIPAA compliance status -- prerequisite for healthcare traction
- Data delivery mechanism -- how clean structured data is returned to the customer (API webhook, direct CRM sync, CSV export) determines integration complexity and stickiness
- Pricing model and current deal sizes
- Whether there are any engineers beyond the two founders -- building and maintaining multi-channel infrastructure with a two-person team requires careful scope management

---

## 11. Founder Interview Questions

1. You claim to instantly convert any existing form into an AI conversation -- can you walk through exactly what that process looks like for a complex conditional form (one with branching logic based on prior answers), and what happens when the existing form has logic that the conversational AI cannot directly replicate?

2. The response rate improvement claim is the core ROI argument. Do you have measured baseline-versus-RowFlow data from current customers, and if so, what is the actual improvement in completion rates you are observing?

3. Jack, you built high-volume intake and onboarding systems at Uber, Shef, and Faire. If you had had RowFlow when you were at Faire, what specific flow would you have replaced first, and what would the measurable impact have been?

4. The multi-channel delivery (text, Slack, embedded) is a differentiator, but each channel has different integration complexity and compliance requirements. How have you prioritized which channels to build first, and which channel is driving the most customer value today?

5. HIPAA compliance is a prerequisite for healthcare and a significant revenue opportunity. Where are you in that certification process, and what is the engineering lift required to achieve it?

6. Your primary competitive risk is Typeform or a similar incumbent adding AI conversation natively. What is your read on their roadmap, and how much time do you believe you have to establish a moat before they get to feature parity?

7. The clean structured data output -- how is this delivered to the customer today? Can you describe a specific customer integration: where does the data land, in what format, and what does the customer do with it next?

8. Alec, you came from Virtu Financial (quantitative trading) and Meta (engineering). What has that background taught you that is directly applicable to building RowFlow -- and what has been the steepest learning curve in going from quant trader and SWE to enterprise sales founder?

9. Two founders building multi-channel infrastructure (SMS API, Slack integration, web embed, AI conversation engine, data delivery) is an aggressive scope for an early-stage team. What have you explicitly decided not to build yet, and what are you relying on third-party services or APIs to handle?

10. Harj Taggar backed this company at S25. What was the specific insight or evidence that convinced him -- and what do you think is the biggest thing he is still uncertain about that you need to prove in the next 12 months?
