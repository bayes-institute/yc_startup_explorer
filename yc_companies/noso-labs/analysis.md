# NOSO LABS — Investment Memo

**Batch:** S25 (Summer 2025) | **Stage:** Pre-seed/Seed | **Location:** San Francisco, CA | **Team:** 6 | **GP:** Jon Xu

---

## 1. Industry Reality and Underlying Pain

Home services — HVAC, plumbing, electrical, pest control, roofing — is a $600B+ market in the United States alone. It is defined by one structural paradox: the technical experts who deliver the service are almost universally poor at the two activities that create the most business value beyond direct labor.

The first is **diagnosis**: HVAC technicians face a system that can fail in dozens of ways with overlapping symptoms. A tech with 20 years of experience pattern-matches quickly and accurately. A tech with 2 years of experience misses the root cause 30-40% of the time, leading to callbacks, warranty disputes, and customer churn.

The second is **sales**: after diagnosing a problem, technicians must present repair vs. replacement options, quote add-on services, and close the job — all on the doorstep, under time pressure, without sales training. Industry data shows technicians leave 20-40% of potential revenue on the table during a typical service call because they lack the skills, tools, or follow-up discipline to capture it.

The third bottleneck is **paperwork**: after completing a job, technicians must document the work, update the CRM, log parts, schedule follow-ups, and send estimates — consuming 30-45 minutes per job on average.

The combined result: a $600B market operating at a fraction of its potential revenue-per-technician, with unsold estimates rotting in quote folders and follow-up calls never made. Industry estimates suggest 60-70% of unconverted service estimates receive no follow-up within 72 hours — the window when conversion rates are highest.

---

## 2. Why This Problem Deserves a Company Now

Three shifts made this solvable now:

- **Voice AI latency is below perceptible threshold**: Technicians cannot use apps while working — their hands are dirty, they are under a unit, or they are mid-conversation with a customer. A texting interface (which Noso uses) solves the hands-free problem without requiring a new app to be installed or learned.
- **LLMs can structure unstructured conversational input**: A technician texting "replaced capacitor, customer asked about tune-up, quoted $150 but did not close" is interpretable by an LLM that can create a CRM record, draft a follow-up message, and flag the unconverted estimate — automatically.
- **The home services industry has reached a digitization inflection**: CRMs like ServiceTitan, Jobber, and Housecall Pro are now standard in mid-sized home services companies. There is an integration layer to connect to and an expectation of data-driven operations that did not exist 5 years ago.
- **Unconverted estimate follow-up is a proven ROI lever**: The case study data Noso has published shows consistent recovery of $50,000-$145,000 in revenue per company from unsold estimates — estimates that sat in a system and were never followed up because no human had time to call.

---

## 3. What Customers Did Before

Before Noso, home services companies handled unconverted estimates and follow-up through:
- **Manual dispatcher calls**: Office staff calling through a list of open estimates — inconsistent, time-consuming, and perpetually deprioritized in favor of incoming scheduling calls
- **Templated email campaigns**: ServiceTitan's built-in campaign tools sending generic follow-up emails — low personalization, poor conversion rates
- **Technician callbacks**: Expecting field techs to call back customers after the job — almost never happens because techs are immediately dispatched to the next call
- **No follow-up at all**: The default for the majority of smaller operators; estimates not closed at the door are simply abandoned
- **Sales coaches and training programs**: Companies like Service Excellence Training or Nexstar Network offer technician sales training — valuable but expensive, not scalable to every interaction, and not solving the follow-up problem

---

## 4. Product Mechanics

Noso's workflow is elegantly simple for the technician:

1. **Tech completes job**: Noso sends an automatic text to the technician
2. **Tech replies**: A free-form text reply captures what happened — diagnosis, work done, unconverted opportunities, customer sentiment
3. **AI handles 95%**: The AI agent drafts and sends customer follow-up messages, updates the CRM record, syncs with ERP, and flags closed vs. open items
4. **5% escalated**: Complex situations (financing requests, approvals needed, customer complaints) surface to the back-office dashboard for human review

The customer-facing outreach (follow-up texts and calls to homeowners) is also automated — Noso sends personalized follow-ups referencing the specific estimate, job, and technician by name, dramatically outperforming generic email campaigns.

**Integrations**: Syncs directly with major home services CRMs (Salesforce noted explicitly; ServiceTitan, Jobber likely). Setup time claimed at under 5 minutes. No app download required for technicians.

**Published case study results**:
- Arctic Air Fort Myers: $63,478 recovered across 27 deals (AI close rate climbing from 9% to 12%)
- Big Mountain Heating and Air: $116,698 in 17 deals in first five weeks (62.5% customer response rate)
- Sewer Squad: $145,449 recovered across 26 deals ($121K from unsold estimates, $23K from service-ticket turnover)
- Service Professionals: $97,398/month average from a 30-technician fleet
- Fox and Sons: $108,405 across 40 deals (96% automated)
- Personal Plumbing: $49,506 extra revenue with AI close rate climbing from 9% to 20%

All cases report 95-97% AI automation of the follow-up workflow.

**Compliance**: SOC 2 Type I and Type II certified, GDPR, and CCPA compliant — important for enterprise home services operators handling significant customer PII.

---

## 5. Key Wedge and Differentiation

The wedge is **unconverted estimate recovery** — a specific, quantifiable revenue leak that every home services operator understands and that produces immediate, measurable ROI. This is not a vague efficiency improvement — it is a number a business owner can find in their ServiceTitan report and compare against what Noso recovers.

The differentiation has three layers:

1. **No-app technician interface**: Competing with adoption friction is the biggest challenge in field service software. Noso sidesteps it entirely by using SMS — a technology every tech already uses — rather than requiring app installation, training, or behavioral change.
2. **Outcome-oriented AI**: The AI is not generating reports or dashboards — it is closing revenue. Case studies show AI close rates of 9-20%, with 95-97% automation. This is a closed-loop revenue generation system.
3. **Domain-specific AI starting from HVAC**: Winston Chi's HVAC background and Alex Xi's ML expertise (Code LLM at ByteDance AI scale) means the AI is being trained on the specific failure modes, part nomenclature, and diagnostic logic of one trade first — creating accuracy and relevance that generic AI tools cannot match.

---

## 6. Customer Profile

**Primary buyer**: Owner or Operations Manager of a home services company with 10-100 technicians. Revenue range: $3M-$30M annually. Already using a CRM (ServiceTitan, Jobber, Housecall Pro). The defining characteristic is a significant volume of unsold estimates visible in their CRM and no systematic process for following up.

**Company types**: HVAC, plumbing, electrical, pest control, and other residential and light commercial trades — any trade where field technicians diagnose and sell in the same visit.

**Psychographic**: Operationally sophisticated enough to use a CRM, hungry enough for growth to consider new tools, and frustrated enough with manual follow-up failure that the ROI case lands immediately. The case study companies — Arctic Air, Big Mountain, Sewer Squad — are representative: regional operators with multiple technicians and a clear revenue gap between estimates written and estimates closed.

---

## 7. Business Model and Pricing

Pricing is not publicly disclosed. Given the case study economics, the likely model:

- **Percentage of recovered revenue**: A success-based fee (5-15% of revenue recovered through Noso-automated follow-ups) aligns incentives perfectly and eliminates the cost objection from budget-constrained operators
- **Monthly SaaS subscription**: Flat monthly fee tiered by technician count or estimate volume — simpler to forecast but requires proving value before commitment
- **Hybrid**: Monthly base fee plus performance fee on recovered revenue

Published case studies show $49,000-$145,000 in recovered revenue per company across relatively short time horizons. A 10% success fee on $100,000 in recovered revenue is $10,000 — suggesting meaningful LTV per customer if the pipeline of unsold estimates is continuously replenished (which it is in any active home services business).

---

## 8. Competitive Landscape

| Player | Approach | Gap vs. Noso |
|---|---|---|
| ServiceTitan | Home services CRM with built-in marketing campaigns | Generic campaigns; no AI diagnostic support; not follow-up-native |
| Jobber | SMB field service management | Campaign tools not AI-native |
| Hatch | Outbound texting for home services | Text-only; no diagnostic AI; no CRM record generation |
| Rilla | Sales coaching for field service via conversation AI | Coaching and training layer; not follow-up automation |
| Roostr | Roofing-specific AI sales | Single vertical; no tech-facing workflow |
| Generic AI tools (Zapier + GPT) | DIY automation | No domain specificity; requires technical setup |

The genuine competitive risk is **ServiceTitan building or acquiring** this capability. ServiceTitan has the customer base, the data, and the financial resources. However: (1) platform companies are historically slow to build point-solution capabilities, (2) Noso's domain-specific diagnostic AI in HVAC is meaningfully differentiated from what a CRM company would build, and (3) by the time ServiceTitan acts, Noso could have network effects from the data of thousands of technician interactions.

---

## 9. Expansion Path

**Phase 1 (current)**: HVAC focus — build the deepest possible diagnostic AI for one trade, prove the revenue recovery model, generate case studies.

**Phase 2**: Horizontal expansion to adjacent trades — plumbing, electrical, pest control — where the follow-up automation model applies directly even before the diagnostic AI is trade-specialized.

**Phase 3**: Diagnostic AI expansion by trade — as Noso accumulates diagnostic interaction data from multiple trades, the AI improves and becomes a selling point not just for follow-up but for in-field decision support. This is the core of the "10x your field techs" vision.

**Phase 4**: Enterprise — large home services franchisors (ARS/Rescue Rooter, HomeTeam Pest Defense) and private equity rollups consolidating the home services industry represent multi-facility accounts with enormous combined estimate volumes. A single PE-backed home services platform with 500 technicians is a 10x+ deal relative to a single operator.

**Long-term**: Data from millions of HVAC diagnostic interactions becomes a proprietary corpus for training trade-specific AI — a defensible moat that no competitor can replicate without the same data collection.

---

## 10. What Is Missing from Public Data

- Pricing structure — not disclosed; unit economics depend heavily on whether this is success-based or subscription
- MRR and customer count — strong case studies but no aggregate revenue or growth data
- CRM integration depth — which specific CRMs are supported and at what level of integration (read-only, bidirectional, full API)?
- Diagnostic AI maturity — how does the HVAC diagnostic AI work: classifier, reasoning system, or structured decision support?
- Customer acquisition channels — how is Noso reaching home services operators: trade associations, direct outbound, CRM partnerships?
- Churn and expansion data — do customers stay, expand (add more technicians), and refer others?
- Alex Xi's specific AI background — "Principal Engineer led Code LLM" at ByteDance suggests large-scale ML infrastructure experience; how is this being applied to HVAC-specific AI rather than code generation?

---

## 11. Founder Interview Questions

1. Your case studies show $50K-$145K in recovered revenue per company. What is your pricing model, and what do the unit economics look like per customer at current scale?
2. Winston, your previous company Butter Technologies was acquired by Grubmarket — what was the exit structure and what did you learn from that experience that you are applying to Noso?
3. The SMS-based interface is a key insight. What percentage of technicians, once onboarded, are actively using the text interface consistently after 30 days? After 90 days?
4. ServiceTitan is the dominant CRM in your target market and has both incentive and resources to build follow-up automation natively. What is your specific strategy for winning and retaining customers before ServiceTitan launches a competing feature?
5. Alex's background is in Code LLM development at ByteDance AI scale. How is that expertise being applied to HVAC diagnostic AI — what is the training data source, and how are you measuring diagnostic accuracy?
6. The home services industry is being rapidly consolidated by PE rollups (Wrench Group, Direct Energy, etc.). Are you targeting PE-backed platforms as an enterprise sales motion, and if so, what does that contract look like?
7. What does your current CAC look like and through which channels are you acquiring customers — is this founder-led outbound, trade association partnerships, or CRM ecosystem referrals?
8. The 95% automation claim is striking. Walk me through what the 5% that escalates to human review looks like — what categories of complexity can the AI not handle?
9. Your roadmap implies expanding from HVAC to other trades. Is the follow-up automation model (trade-agnostic) the primary product, with HVAC diagnostic AI as a secondary differentiator — or is the diagnostic AI the core defensible asset?
10. What does the competitive dynamic look like between Noso and Hatch (outbound texting for home services)? Where do customers consider them instead of you, and how do you position against them in a head-to-head evaluation?
