# Investment Memo: Maive (YC W25)

**Tagline:** AI for Home Services
**Batch:** Winter 2025
**Stage:** Pre-seed / YC
**Team Size:** 2
**Location:** San Francisco, CA
**Website:** maive.ai

---

## 1. Industry Reality and Underlying Pain

Residential roofing is a $60B+ US market characterized by a highly fragmented contractor base and a door-to-door, commission-driven sales model. The economics of roofing sales are brutal: companies spend heavily on lead generation (storm chasers, canvassing, insurance referrals), pay reps on pure commission, and tolerate enormous performance variance. In a typical roofing company, the top 20% of reps close 60-80% of jobs. The bottom half churns frequently, costing the company in recruitment, training, and missed opportunities.

Sales managers have no systematic visibility into what happens during an appointment. The rep knocks the door, delivers a pitch, walks the roof, and either closes or does not -- and the manager learns the outcome only when the job is entered (or not entered) into the CRM. There is no data on what the rep said, how well they followed the company sales playbook, whether they built rapport, whether they tailored to the specific homeowner, or whether they asked for the close. Coaching is anecdotal, training is inconsistent, and reps are largely on their own in the field.

The underlying pain is that contractors leave enormous revenue on the table because they cannot systematically identify what distinguishes great rep performance from poor performance -- and therefore cannot replicate the top performer's playbook at scale.

---

## 2. Why This Problem Deserves a Company Now

AI audio analysis has reached a quality and cost threshold where it is practical to analyze every sales appointment rather than a sampled subset. The same technology wave that powered Gong and Chorus for inside sales is now accessible for field sales -- but no one has built a purpose-built version for the specific dynamics of door-to-door home services sales.

The roofing industry is also at an inflection point. Post-pandemic insurance claims drove a boom cycle that is now normalizing, creating pressure on margins and increasing the premium on sales efficiency. Private equity roll-ups of roofing companies are accelerating, creating buyers who think in terms of operational metrics and want to systematize what previously relied on tribal knowledge. These buyers will invest in technology that demonstrably improves conversion rates.

Outcome-based pricing further reduces the adoption barrier: Maive proposes that contractors pay only when they close a sale. This aligns Maive's incentive directly with the contractor, making the risk of adoption extremely low for a customer already paying reps on commission.

---

## 3. What Customers Did Before

Roofing contractors managing sales performance have historically relied on:

- **CRM job entry as the only feedback signal:** A closed job or a lost job is all the manager knows. No insight into why.
- **Periodic ride-alongs:** A sales manager physically accompanies a rep for a day. Does not scale and creates observer-effect distortions.
- **Commission structure as the only performance lever:** Vary the commission split to incentivize specific behaviors. Crude, delayed, and not tied to specific behavioral improvements.
- **Peer training and morning meetings:** Top performers share tips in group settings. Difficult to measure adoption or impact.
- **Generic sales training programs:** Industry-specific roofing sales courses not tied to the specific company playbook or the specific rep's actual field behavior.

None of these approaches answer the fundamental question: what did my rep do differently at the door today versus what our top closer does?

---

## 4. Product Mechanics

Maive grades every sales appointment against the contractor's specific sales process across multiple call types. The grading system evaluates discrete behavioral checkpoints -- examples from the product include: Built rapport at the door, Tailored to the homeowner, Asked for the close -- each scored on completion, with tracking over time at the rep and company level.

The product appears to use audio recording and AI analysis of field appointments to automatically generate these grades, rather than requiring rep self-reporting. This is the technically hard part: reliably capturing appointment audio in the field (variable acoustics, background noise, varying distances from microphone), transcribing accurately, and mapping conversational content to the specific behavioral framework of each contractor's playbook.

The grading output gives both the rep (immediate feedback on their own performance) and the sales manager (a ranked, searchable record of every appointment) a shared vocabulary for coaching conversations. Over time, the system builds a dataset of rep behavior at the appointment level, enabling analysis of what behavioral patterns correlate with closed jobs.

Outcome-based pricing (pay for a job well done -- only pay when we help you close a sale) requires Maive to track the outcome of every appointment the product analyzed, which in turn drives a valuable data asset: a labeled dataset of sales behaviors and outcomes.

---

## 5. Key Wedge and Differentiation

Three interlocking advantages define Maive's early position:

**Vertical specificity:** The product is built for residential roofing, not for inside sales or generic field sales. This means the AI model can be trained on roofing-specific conversational patterns (adjuster conversations, insurance claim discussions, shingle product comparisons, storm damage walkthroughs), the grading rubrics map to roofing-specific sales stages, and the outcome attribution logic handles the roofing-specific sales cycle. Generic sales AI (Gong, Chorus) is optimized for B2B inside sales; it does not understand the door-to-door homeowner context.

**Outcome-based pricing:** By charging only on closed jobs, Maive removes the adoption risk that has historically prevented small contractors from buying sales technology. The incentive to make the product work is maximized: if Maive is not helping close sales, the contractor pays nothing, but Maive also earns nothing.

**Founder domain credibility:** Both founders come from Dexterity AI, a unicorn robotics company where they built perception and autonomy systems for physical-world robots operating in unstructured environments. The core technical challenge of Maive -- analyzing unstructured audio from unpredictable field environments and extracting structured behavioral signals -- is closely analogous to the perception problems they solved at Dexterity.

---

## 6. Customer Profile

**Primary buyer:** Residential roofing company owners and sales managers with 5-100 reps in the field. These are typically owner-operated or PE-backed regional contractors doing $2M-$50M in annual revenue. The decision-maker cares about close rate, average ticket size, and rep ramp time -- and thinks in terms of jobs closed rather than software subscription costs.

**Ideal initial customer:** A roofing company that has already tried to implement a formal sales playbook and has a sales manager frustrated by inability to measure playbook adherence. These customers have the vocabulary to appreciate what Maive is measuring and the organizational structure to act on the coaching output.

**Secondary buyer (later):** PE-backed roofing roll-ups standardizing sales operations across acquired companies. These buyers have higher ACV potential and a strong motivation to benchmark rep performance across locations.

---

## 7. Business Model and Pricing

The stated model is outcome-based: Maive charges a fee per closed sale that its platform had involvement in coaching. This is likely structured as a per-job fee or as a revenue share on incremental jobs.

The advantages of this model are clear: zero friction for adoption, perfectly aligned incentives. The risks are substantial:

- **Attribution complexity:** If a rep closes a job, was Maive responsible? What is the counterfactual? This creates potential disputes and makes unit economics hard to model in advance.
- **Cash flow timing:** Maive may provide months of coaching before seeing revenue if jobs close slowly.
- **Adverse selection:** Contractors already closing at high rates get the most coaching value but generate the least incremental revenue under an outcome-based model.

A hybrid model -- base platform subscription plus a smaller per-close fee -- would reduce these risks while maintaining the alignment story. This is likely where pricing evolves as the company scales.

---

## 8. Competitive Landscape

- **Gong / Chorus (ZoomInfo):** Enterprise inside sales conversation intelligence. Not built for door-to-door field sales, no home services vertical expertise, overkill for small contractors, pricing not calibrated for SMB.
- **Hatch:** Home services communication automation (text/email follow-ups, review requests). Not a sales coaching product.
- **ServiceTitan / Jobber / Housecall Pro:** Field service management platforms that own the CRM and job management layer for home services. They have distribution and data but no AI sales coaching capability. Potential acquirers or channel partners.
- **NiceJob / Podium:** Reputation management for contractors. Different pain point.
- **Generic field sales AI startups:** Several early-stage companies attempting mobile AI for field sales reps. Maive's moat is vertical depth and outcome-based pricing.

The competitive risk is not from established players (who are not targeting this specific use case) but from other early-stage AI startups that could build roofing-specific versions of their generic field sales product.

---

## 9. Expansion Path

**Vertical expansion within home services:** Residential roofing, then windows and doors, then siding and gutters, then HVAC, then residential solar. Each shares the core dynamic: door-to-door canvassing, field appointments, homeowner decision-making, commission-based reps. The Maive playbook grading system can be adapted to each vertical's specific sales process with relatively limited additional domain work.

**Geographic expansion:** Roofing is heavily concentrated in storm-prone geographies (Texas, Florida, Colorado, Midwest). Establishing beachhead positions in these markets and following storm cycles could drive rapid expansion within the existing vertical.

**Platform expansion:** Once Maive has a dataset of labeled appointment recordings (behavior to outcome), it can build predictive models (which rep behaviors predict close rate), offer rep matching to territory (which rep profile works best in which neighborhood type), and eventually provide real-time coaching during the appointment via earpiece.

**Upmarket:** PE-backed roofing roll-ups doing $100M+ in revenue need enterprise-grade analytics, multi-location benchmarking, and formal playbook management tools -- larger ACV deals that justify a different sales motion.

---

## 10. What Is Missing from Public Data

- Significant positioning confusion in public data: the YC description calls Maive an AI automation platform for contractors, the YC launch title says AI-Native Factory Ops Platform, and the actual website is AI assistant for residential roofing sales reps. It is unclear whether Maive has pivoted, is still finding product-market fit, or has simply not updated public descriptions.
- No traction metrics disclosed -- number of contractors, number of appointments graded, close rate lift, or any revenue data.
- The technical mechanism for capturing appointment audio is not described publicly. Is this a phone app, a dedicated device, or a Bluetooth integration? This is the core UX challenge that determines adoption.
- Attribution logic for outcome-based pricing is not disclosed -- how does Maive determine that a specific closed job was influenced by the platform?
- It is unclear whether the product is live in production with paying customers or still in development/early access.

---

## 11. Founder Interview Questions

1. Your YC description says AI automation platform for contractors and your launch title says AI-Native Factory Ops Platform, but your website is clearly focused on residential roofing sales coaching. What was the original product concept, when and why did you pivot, and what drove you to residential roofing specifically?

2. How many roofing companies are currently using Maive, and what does your outcome-based pricing produce in practice -- what does a typical contractor pay per month, and what close rate lift are you delivering?

3. What is the technical mechanism for capturing appointment audio? Is the rep recording themselves, is there a phone app running in background during the appointment, or something else? What completion rate do reps achieve in submitting appointment recordings?

4. How do you handle the attribution problem in outcome-based pricing -- specifically, how do you determine that Maive was causally responsible for a closed job rather than a job that would have closed anyway?

5. Both of you spent significant time building physical robotics perception systems at Dexterity. How directly does that technical background transfer to the audio analysis challenge in Maive, and what has been the hardest technical problem you've encountered?

6. The residential roofing market has seasonal and catastrophic-event dynamics (storm seasons drive demand spikes). How does this volatility affect your revenue model, and have you thought about how to smooth it?

7. ServiceTitan, Jobber, and Housecall Pro collectively own the CRM and job management layer for most professional roofing contractors. Have you approached any of these platforms about partnership or integration, and what was the response?

8. What does the typical sales cycle look like for signing a new roofing contractor? Who makes the buying decision, what objections do you encounter, and how long from first conversation to active usage?

9. David holds 15 patents across robotics and aerospace engineering. Are any of these relevant to the core Maive product, or are the patents in areas that do not intersect with your current work?

10. Residential roofing feels like a beachhead. What is the 5-year vision -- do you see Maive as a vertical AI company that dominates home services, or as a sales intelligence platform that expands into B2B field sales more broadly?
