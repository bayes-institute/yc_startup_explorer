# Nomi — Investment Memo

**Batch:** P25 (Spring 2025) | **Stage:** Pre-seed | **Location:** Paris, France | **Team:** 5

---

## 1. Industry Reality and Underlying Pain

Sales is the highest-leverage function in any B2B company, yet it remains stubbornly inconsistent. The best rep at a company often outperforms the median by 3-5x in the same territory, selling the same product. The gap is almost never product knowledge — it is real-time judgment: knowing when to pivot a pitch, how to deflect a competitor mention, when to press and when to back off. Traditional sales enablement — playbooks in Notion, pre-call coaching, call recordings for post-mortem review — all share the same fatal flaw: they deliver insight after the conversation has already ended, or require reps to break mental state mid-call to look something up.

The average sales rep spends 21% of their time on CRM data entry (Salesforce State of Sales). Onboarding new reps to full productivity takes 4-6 months in most organizations. While tools like Gong and Chorus do excellent post-call analysis, they have not solved the latency problem: by the time you learn what you should have said, the deal has already tilted.

---

## 2. Why This Problem Deserves a Company Now

Three things converged to make real-time in-call AI assistance viable in 2024-2025:

- **Sub-500ms speech-to-text inference** at commodity prices (Deepgram, AssemblyAI, Whisper derivatives) means transcription can now run fast enough that an AI response during a live call is not disruptively laggy.
- **LLMs with strong few-shot reasoning** mean that a well-structured playbook fed into context can produce contextually appropriate responses without extensive fine-tuning.
- **The commoditization of meeting bots** (Recall.ai infrastructure) made it cheap to embed a passive listener into Zoom, Meet, and Teams.

The result is a category where the technical foundation has caught up to a very old sales training aspiration: the ability to whisper good advice into a rep's ear in real time.

---

## 3. What Customers Did Before

Before Nomi, sales teams cobbled together a fragmented stack:
- **Static playbooks** (Notion, Google Docs, internal wikis) that reps could not consult mid-call without losing the thread
- **Pre-call briefing docs** prepared manually or via tools like Clari or Outreach — useful for preparation, useless during the call itself
- **Live manager shadowing and coaching** — high-quality but unscalable; works for 1-2 reps, breaks down at 10+
- **Post-call review in Gong or Chorus** — valuable for aggregate pattern learning but offers no in-the-moment correction
- **Memory and improvisation** — the primary tool for most reps, which explains why rep performance variance is so high

---

## 4. Product Mechanics

Nomi operates as a floating overlay on top of video conferencing software (Zoom, Google Meet, Teams). It listens passively to the conversation via a meeting bot, transcribes in real time, and runs the transcript through a model loaded with the company's sales playbook, competitive intelligence, and historical call patterns.

Key feature surfaces:
- **Real-time phrase suggestions**: contextually appropriate next moves, phrased for the rep to say directly or adapt
- **Dynamic battle cards**: when a competitor is mentioned by name, the relevant win angle surfaces automatically
- **Deal risk alerts**: signals when the call is trending toward objection, disengagement, or stall
- **Automatic CRM sync**: post-call, notes, next steps, and deal stage updates push to Salesforce, HubSpot, or Pipedrive without rep action
- **Playbook builder**: captures top-rep patterns and propagates them across the team

The claimed headline outcome is a 12% average increase in close rates. Pricing tiers reflect three AI latency tiers: <500ms (Professional), <300ms (Enterprise), and <100ms (Platform) — signaling the core technical differentiation is speed of inference.

---

## 5. Key Wedge and Differentiation

Nomi's wedge is the **playbook-as-living-document** concept: rather than a static reference doc, the playbook continuously learns from call outcomes and incorporates what top performers are doing. This creates a compounding data advantage — the more calls Nomi ingests, the better the suggestions get for that specific company's customers, objections, and deal dynamics.

The differentiation against incumbent post-call tools (Gong, Chorus, Clari) is timing: Nomi is in-the-moment, not retrospective. Against simpler real-time tools (Salesken, Sybill), Nomi's angle is custom model training and the Paris-based team's potential to serve the European mid-market with GDPR-native architecture — a meaningful moat for EU enterprise buyers who cannot route call audio through US servers without DPA scrutiny.

The on-premise deployment option at the Platform tier signals Nomi is already thinking about enterprise deals where data residency is non-negotiable.

---

## 6. Customer Profile

**Primary buyer:** VP Sales or Head of Revenue Operations at a B2B SaaS company with a 5-50 person sales team. The company is past founder-led sales but not yet at full RevOps maturity — the window where rep consistency matters most and playbook knowledge transfer is the biggest bottleneck.

**Secondary buyer:** Enterprise RevOps teams standardizing coaching and onboarding across large distributed sales organizations.

**User:** Individual account executives and SDRs doing outbound or inbound discovery and demo calls. The product must be invisible enough not to disrupt conversation flow and trustworthy enough that reps act on its suggestions under pressure.

**Geography:** Initially Paris-based, giving Nomi natural access to European B2B SaaS companies where GDPR compliance is a meaningful differentiator vs. US-headquartered alternatives.

---

## 7. Business Model and Pricing

Nomi operates a **per-seat SaaS** model with three tiers:

- **Professional**: Entry tier, email support, basic analytics, <500ms latency, 3 suggestions per turn
- **Enterprise**: Priority support, unlimited suggestions, <300ms latency, advanced analytics, guided onboarding, 99.9% SLA
- **Platform**: Dedicated CSM, white-glove onboarding, on-premise deployment option, <100ms latency, 99.99% SLA

Annual billing saves 20%. CRM integrations (Salesforce, HubSpot, Pipedrive, Attio) are included across tiers. Specific dollar pricing is not publicly disclosed.

The model is structured for land-and-expand: start with a pilot team, prove close-rate improvement, expand to the full org. The CRM integration creates workflow stickiness — once Nomi owns post-call data entry, removing it requires deliberate manual migration.

---

## 8. Competitive Landscape

| Player | Positioning | Gap vs. Nomi |
|---|---|---|
| Gong | Post-call analytics, conversation intelligence | Retrospective only; no in-call guidance |
| Chorus (ZoomInfo) | Same as Gong | Same limitation |
| Clari | Revenue forecasting, pipeline management | Different layer; no live coaching |
| Salesken | Real-time call guidance | Less sophisticated playbook customization; India-focus |
| Sybill | Real-time AI summaries | Post-call heavy; no live suggestions |
| Avoma | Meeting intelligence and coaching | Post-call focused |
| Second Nature | Sales coaching simulation | Training tool, not live production |

The real-time guidance category is early. Nomi's primary strategic risk is not existing point competitors but the major CRM platforms building it in: Salesforce Einstein and HubSpot AI are investing in real-time sales assistance. The question is whether a pure-play tool with faster iteration and deeper playbook customization can outpace bundled CRM offerings before losing distribution.

---

## 9. Expansion Path

**Near-term**: Expand from founder-led pilot teams to mid-market RevOps buyers. Add language support beyond English and French to serve the broader European market.

**Medium-term**: Build out the revenue intelligence layer — moving from in-call coaching to pre-call preparation (who to call, what angle to take, which deal is at risk). This is the Clari/Gong overlap zone, where ARR per customer is significantly higher.

**Long-term**: Own the sales operating system — the single pane from which revenue leaders manage pipeline, coaching, playbook, and forecasting. The data flywheel from millions of call moments is the defensible asset. A potential enterprise angle: API or white-label access for CRM platforms wanting to embed real-time guidance without building it themselves.

---

## 10. What Is Missing from Public Data

- Specific pricing dollar amounts — tiers are described but prices are not published
- Current ARR or customer count — no public revenue metrics
- Close rate improvement methodology — the 12% claim needs validation: is this self-reported, A/B tested, or anecdotal from a small sample?
- Churn and expansion rates — critical for understanding whether rep adoption is durable beyond the initial novelty period
- Named customer case studies — the case studies and customer stories pages both show "coming soon"
- Playbook learning mechanism — how many calls are required before the model meaningfully adapts?
- Team structure — Swan Beaujard is listed as sole founder; team of 5 likely includes co-founders but equity and roles are unclear

---

## 11. Founder Interview Questions

1. The 12% close rate improvement is the headline metric — how was it measured, over what sample size and time horizon, and is there a control group or is this a pre/post comparison?
2. What is your current ARR and month-over-month growth rate since launch?
3. You are listed as the sole founder in YC materials — who are your technical co-founders or key hires, and how is equity structured among the team of 5?
4. European enterprise buyers have deep GDPR concerns about routing call audio through third-party AI systems. Walk me through your data architecture — where does audio go, how long is it retained, and can you demonstrate on-premise deployment today?
5. Gong and Chorus have strong distribution through Salesforce and HubSpot partnership ecosystems. How are you acquiring customers today, and what does your CAC look like versus a 12-month LTV projection?
6. The playbook-as-living-document is your core differentiation claim. How does the model actually learn from call outcomes — is this supervised feedback from managers, implicit signal from CRM deal outcomes, or something else?
7. What is your rep adoption rate post-onboarding? Do reps keep Nomi open for the full call duration, or does usage drop off after novelty wears off?
8. Salesforce Einstein and HubSpot AI are moving into real-time guidance. What is your response to the bundling threat, and which customer segment do you believe is most defensible for a pure-play tool?
9. What does your enterprise sales motion look like — who signs the contract, who champions it internally, and how long is the typical evaluation cycle?
10. You are building from Paris. What is your specific plan and timeline for breaking into the North American market, where most enterprise SaaS budget and the dominant competitors are concentrated?
