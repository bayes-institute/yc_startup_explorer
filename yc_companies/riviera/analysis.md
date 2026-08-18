# Riviera - Investment Memo

**Company:** Riviera
**Batch:** W25 (Winter 2025)
**Stage:** Early (2 founders)
**Location:** San Francisco, CA
**Tagline:** AI Employees for Hotels
**Website:** https://www.withriviera.com/

---

## 1. Industry Reality and Underlying Pain

Hospitality is simultaneously one of the most service-intensive and labor-constrained industries in the global economy. Hotels are fundamentally communication businesses -- their relationship with guests is mediated through constant touchpoints: pre-arrival inquiries, reservation changes, in-room requests, dining orders, concierge questions, complaint resolution, and checkout. The quality of these interactions determines the guest experience, drives reviews, and directly affects RevPAR and repeat booking rates.

The structural problem is that the economics of staffing cannot scale with the volume of communication guests expect. A mid-market hotel with 200 rooms may field 300-500 phone calls per day spanning a dozen languages, 24 hours a day. Maintaining a front desk team large enough to answer every call immediately -- especially during peak check-in windows, late-night hours, and high-occupancy weekends -- is economically prohibitive. The result is chronically understaffed phone lines: guests hear hold music or voicemail, hang up, and book elsewhere or leave negative reviews.

Older alternatives have failed to solve this. IVR systems create frustrating, impersonal interactions that degrade brand experience. Human call centers are expensive and introduce quality variability. The hotel industry has been waiting for a solution combining the cost economics of automation with the quality of a well-trained human employee.

---

## 2. Why This Problem Deserves a Company Now

Voice AI has crossed a quality threshold in 2024-2025 that makes the hospitality use case tractable for the first time. Three capabilities define this threshold: (1) natural-sounding voice synthesis indistinguishable from a competent human employee across typical call content; (2) real-time language detection and switching, enabling multilingual conversations without pre-selection or routing; and (3) accurate intent recognition and action completion across the specific task types hotels encounter -- reservation changes, dining orders, spa bookings, housekeeping requests, and general information queries.

Prior generations of voice AI failed on all three dimensions. The voices were obviously robotic, language handling required caller selection before the conversation began, and intent recognition could handle only narrow, scripted workflows. The technological ceiling that prevented competitive product delivery has materially risen.

Equally important is the integration challenge. Hotel technology stacks are notoriously fragmented: property management systems (Opera, Mews, Cloudbeds), point-of-sale systems, loyalty program databases, and housekeeping management software rarely share data natively. Building a voice AI that can actually answer questions and take actions requires deep integrations that are a significant barrier to entry for new competitors.

---

## 3. What Customers Did Before

Hotels have managed the phone communication problem through a combination of approaches. First, human front desk staff: the gold standard for guest experience but expensive, shift-dependent, and unable to scale during peaks or cover overnight hours at small properties. Second, IVR phone trees: direct callers through menus of options, can handle routing and basic information retrieval, but create a frustrating guest experience. Third, outsourced call centers: third-party operators who handle overflow calls, but they lack deep property-specific knowledge and introduce brand inconsistency. Fourth, missed calls to voicemail: the default outcome when no one is available, which translates directly to lost bookings and guest satisfaction failures.

No prior solution has combined 24/7 availability, human-quality voice interaction, multilingual capability, and integration with hotel operational systems in a product accessible to mid-market properties.

---

## 4. Product Mechanics

Riviera builds and operates AI voice agents trained on hospitality-specific data and integrated with each hotel's existing operational software. The core agent handles inbound phone calls and text messages, answering the full spectrum of guest inquiries in any language -- with automatic language detection and switching within the call.

Key capabilities: (1) multi-channel handling -- phone calls and text messages from a single AI employee; (2) real-time language detection -- identifies guest language within the first few words and maintains consistency through the call; (3) action completion -- actual booking, reservation modification, dining order placement, and housekeeping request logging in the hotel's systems; (4) seamless human handoff -- when a request exceeds the AI's scope, it transfers to available staff with full context; (5) parallel call handling -- unlimited concurrent calls, eliminating queue and wait time.

The drag-and-drop deployment interface and "designed for the way hotels actually work" positioning suggest attention to the operational reality that hotel technology staff are not engineers -- implementation cannot require significant technical capability on the customer side.

---

## 5. Key Wedge and Differentiation

The key wedge is the hospitality-specific training and integration stack. Generic voice AI (Twilio Autopilot, Google CCAI) requires significant customization to handle the vocabulary, workflows, and systems of hotel operations. Riviera enters with domain-specific training data -- the questions guests actually ask, the workflows hotels actually use -- already baked in, reducing implementation burden dramatically.

The language-switching capability is a specific differentiator: automatic detection and switching without guest action is meaningfully different from asking a guest to "press 2 for Spanish." In markets with diverse international guest populations (urban hotels, resort destinations), this capability alone removes a friction point that IVR systems have always imposed.

The integration depth with existing hotel software is a competitive moat that compounds over time. Each new PMS, POS, and loyalty system integration makes Riviera's solution more complete and harder to replicate. This is a classic infrastructure moat: the work of building integrations is time-consuming and unglamorous, which discourages new entrants but delivers outsized value to customers.

The founders bring relevant technical credentials: Shaun Lane (UC Berkeley CS, Amazon engineering) and Daniel Tyshler (Stanford CS, SpaceX engineering, health-tech) -- strong technical depth with prior exposure to regulated, integration-heavy technology environments.

---

## 6. Customer Profile

The primary target is the independent hotel and mid-market hotel chain -- properties with 50-500 rooms that have meaningful call volume but cannot justify the cost of a dedicated phone team or sophisticated enterprise telephony solution. These properties feel the pain most acutely: large enough to lose significant revenue to missed calls, but not large enough to have solved the problem through enterprise infrastructure.

The buyer is typically the general manager or director of operations. The procurement cycle in hospitality tends to be short for technology that directly addresses a visible operational pain. The ROI calculation is direct: reduced staffing cost or staffing redirected to higher-value guest interaction, plus recovered revenue from calls that would otherwise result in abandoned bookings.

---

## 7. Business Model and Pricing

No public pricing page was available. The most likely model is a monthly subscription per property, potentially with a per-call or per-action consumption layer for high-volume properties. Hospitality SaaS typically prices at $200-$2,000/month per property depending on size and feature depth.

The pricing leverage point is the labor cost offset framing: if Riviera can demonstrate that one AI employee replaces a meaningful fraction of a part-time or full-time front desk position, the ROI justification is straightforward. At $35,000-$50,000 annually for a full-time front desk employee, a $12,000-$24,000/year AI phone agent is a compelling offer even before accounting for 24/7 coverage and unlimited call capacity.

---

## 8. Competitive Landscape

**Generic voice AI platforms:** Twilio, Google CCAI, Amazon Connect. Enterprise infrastructure requiring significant customization and integration work. Positioned as platforms for large enterprise, not turnkey solutions for individual hotels.

**Vertical hospitality competitors:** Canary Technologies (guest messaging and upselling), Duve (guest experience platform), HiJiffy (European market, primarily chat). Canary has a strong position in guest messaging and upselling, though their focus has been text/SMS rather than voice.

**Call center outsourcing:** Global Response, Teleperformance, ALICE Technologies. Human-staffed, expensive, and not available as an AI product. These are the status quo competitors.

The key competitive dynamic is whether hospitality voice AI concentrates around a few winners who build the deepest integrations and training data, or fragments across many point solutions. The integration moat favors early movers.

---

## 9. Expansion Path

The natural expansion sequence from a single AI phone receptionist: (1) add channels -- SMS/text handling, WhatsApp for international properties, email response; (2) expand tasks -- proactive outreach (pre-arrival messages, checkout reminders), upselling and revenue management (room upgrade offers, dining reservations, spa bookings); (3) expand property types -- from independent hotels to boutique chains, resort properties, vacation rental management companies; (4) expand geographies -- European and Asian hotel markets have similar staffing constraints and in some cases more acute multilingual requirements.

The data flywheel is important: every conversation Riviera's agents handle generates training data specific to hospitality workflows, objection types, and guest behavioral patterns. This advantage compounds over time and is not accessible to a competitor starting from a generic voice AI base.

Revenue model expansion could include a performance-based layer: a percentage of attributable booking value recovered from calls that would otherwise have been missed or abandoned.

---

## 10. What Is Missing from Public Data

Critical unknowns: (1) customer count and geography -- how many hotels are currently live on Riviera?; (2) integration depth -- which PMS systems (Opera, Mews, Cloudbeds) are currently supported, and what percentage of the target market does that coverage address?; (3) call completion and accuracy rates -- what percentage of inbound calls does the AI agent fully resolve without human handoff?; (4) customer retention -- hospitality technology has historically high churn due to ownership changes and cost sensitivity; (5) the founders' prior hospitality or sales experience -- the technical credentials are strong, but hospitality is a relationship-driven sales environment.

---

## 11. Founder Interview Questions

1. How many hotels are currently live on Riviera, and what does the onboarding-to-live timeline look like -- from signed contract to first live call handled by the AI agent?

2. Which property management systems are currently integrated, and what is the integration coverage across the properties in your current pipeline? How are you prioritizing the integration roadmap?

3. What percentage of inbound calls does the AI agent fully resolve without transferring to a human, and how does that figure vary between simple requests (hours, directions) and complex tasks (reservation modifications, complaints)?

4. The hospitality market has extremely high relationship dependency in sales -- most technology purchasing decisions flow through personal relationships with general managers and regional management. How are you building those relationships, and what does your current sales motion look like?

5. Language detection and switching is a key differentiator. What languages are currently supported, and how does the system perform on languages with limited training data? What is the false-detect rate when a guest switches languages mid-call?

6. Hotels are heavily seasonal, with dramatic call volume swings during peak periods. How does your pricing and infrastructure model handle seasonal peaks -- is there a volume component, and how does the system scale without quality degradation?

7. What is your current monthly recurring revenue, and what is the typical contract value per property? Are you seeing any multi-property deals with small chains?

8. Guest experience is a double-edged sword for voice AI: if the AI makes a mistake, the hotel's brand suffers directly. How do you handle errors, and what is the feedback and correction loop when the AI provides incorrect information to a guest?

9. Several larger companies (Canary, Duve, Oracle Hospitality) have broad distribution in hotel technology and the resources to build voice AI features. What is your strategy for growing fast enough to build a defensible position before one of these incumbents enters your specific market?

10. The founders both come from technical backgrounds without direct hospitality industry experience. How have you developed your domain expertise, and who are the hospitality industry advisors or early customer advocates who have shaped your product understanding?
