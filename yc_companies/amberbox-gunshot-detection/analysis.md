# AmberBox Gunshot Detection — VC Analyst Investment Memo

**YC Batch:** W16 | **Location:** Hamilton, Bermuda | **Category:** Security / Physical Security / IoT
**Team:** Unknown | **Founded:** 2015 | **Website:** https://amberbox.com/
**Data Confidence:** Medium — Website crawled with substantive product description; company is over a decade old; limited recent external coverage; no named founders in YC profile.

---

## Industry Reality and Underlying Pain

Active shooter incidents in the United States have become a persistent and escalating public safety crisis. According to FBI data, the number of active shooter incidents in the US has increased significantly over the past decade, with particular frequency in schools, workplaces, houses of worship, and public spaces. The defining characteristic of an active shooter incident is speed: response time is the primary determinant of casualty count, and the difference between a 10-minute police response and a 15-minute response can translate to multiple additional casualties. Traditional building security systems — cameras, access control, motion detectors — were not designed for active shooter response. They detect presence and record events; they do not automatically identify a shooting in progress and alert law enforcement in real time.

The indoor gunshot detection problem is specifically distinct from outdoor gunshot detection. ShotSpotter (now SoundThinking) has addressed outdoor gunshot detection for urban law enforcement since the 1990s using acoustic sensors on utility poles and buildings. But indoor gunshot detection requires fundamentally different hardware and algorithms because of the acoustic environment: gunshots inside buildings generate complex reflections, the signal propagates differently through walls, and distinguishing a real gunshot from a truck backfire, a dropped weight in a gym, or a balloon popping requires higher specificity in the detection algorithm. False alarms in indoor settings are extremely costly — they trigger evacuations, law enforcement responses, and psychological trauma, and create liability for both vendors and building operators.

AmberBox addresses this specific problem: indoor gunshot detection with low false alarm rates for buildings like corporate headquarters, banks, schools, and public facilities.

## Why This Problem Deserves a Company Now (Historical Context)

AmberBox was founded in 2015 and entered Y Combinator in the Winter 2016 batch, a period when active shooter incidents were already a serious concern but when the commercial market for indoor detection technology was nascent. The timing drivers were: (1) increasing frequency and visibility of mass shooting events creating budget allocation for active shooter preparedness at corporate, school, and government levels; (2) maturation of IoT hardware at cost points that made per-room deployment economically feasible; (3) integration with E911 certified communications platforms enabling automatic police dispatch without requiring a human to call 911; and (4) growing enterprise security spending from Fortune 500 companies and financial institutions that viewed their security obligations to employees as a legal and reputational necessity.

Ten years later, the market context has evolved. School safety spending has increased dramatically. CISA (Cybersecurity and Infrastructure Security Agency) has formalized guidance on active shooter preparedness. And the technology landscape has developed, with both new entrants and acquisitions changing the competitive dynamics.

## What Customers Did Before

Before AmberBox, buildings had no automated gunshot detection capability. The standard approach was: (1) rely on employees or bystanders to call 911 after they hear or witness a shooting, which introduces a 1-3 minute lag before law enforcement is even notified; (2) depend on security guards to detect and respond, which is unreliable given the fraction of building square footage that can be actively monitored; (3) post-incident camera review, which is retrospective not preventive. AmberBox's website explicitly claims an average reduction of 5 minutes in police response time compared to the traditional human-initiated 911 call workflow. In an active shooter context, 5 minutes is potentially the difference between a contained incident and a mass casualty event.

## Product Mechanics

Based on the crawled homepage, AmberBox operates through three layers. Detection: dedicated hardware detectors installed throughout a building use a patented "tri-factor authentication" algorithm combining percussion analysis, audio analysis, and infrared detection to identify a firearm signature. The tri-factor approach is the key technical differentiator — by requiring all three sensor modalities to confirm before triggering an alert, AmberBox claims a "near-zero false alarm rate." Detection is described as occurring in 3.6 seconds. Notification: upon activation, the system automatically contacts law enforcement via an E911-certified telecommunications platform (meaning the alert goes directly to the 911 dispatch center as a certified emergency call, equivalent to a human 911 call) and simultaneously notifies building security representatives. Response: the cloud-based AmberBox Response Platform provides real-time data on the evolving incident — location of detected gunshots, perpetrator movement tracking, and integration with other building security systems (cameras, access control, mass notification for evacuation alerts). The system requires only a high or low voltage power supply for installation — no wired data connection — which simplifies deployment in retrofitted buildings.

The "no real-time audio transmitted" privacy feature is an important product design choice: the system processes audio locally and only transmits alerts, not continuous audio streams, which addresses the significant privacy concerns that arise from always-on audio monitoring in workplace and school settings.

## Key Wedge and Differentiation

The key technical differentiation is the tri-factor authentication (percussion, audio, infrared), which AmberBox claims delivers near-zero false positive rates. False alarm rate is the most critical commercial variable in this product category: a system that generates false alarms even once per month is unusable in a corporate or school environment because each false alarm triggers a 911 response, potential evacuation, and significant disruption and cost. The infrared component is distinctive — most competing acoustic-only gunshot detection systems use sound alone and have higher false positive rates in complex building environments.

The E911 certification is also a meaningful differentiator. An E911-certified alert goes directly to 911 dispatch as a verified emergency, reducing the time for law enforcement to receive and respond to the alert compared to a security guard calling 911 through a standard phone line. For enterprise and financial institution buyers, this certification also provides legal and liability clarity.

## Customer Profile

The primary customer is security decision-makers at large enterprises, financial institutions (the homepage features a testimonial from a "Senior VP Security, Leading US Bank"), schools, and other facilities with significant security budgets. The buyer is the VP of Security, Chief Security Officer, or Director of Physical Security. The user is the building security team and potentially integration partners (security systems integrators). Sales cycles in enterprise physical security are long — 6-12 months — and involve physical security assessments, IT security reviews, legal review, and often pilot deployments before full deployment. The bank testimonial suggests AmberBox has at least one significant financial institution as a reference customer, which is a strong endorsement given the sophistication of financial institution security requirements.

## Business Model and Pricing

Pricing is not publicly listed. Physical security hardware-plus-software products of this type typically generate revenue through: hardware sales (upfront cost of detectors per room), installation and professional services (often done through security integrators as channel partners), and annual subscription fees for the cloud response platform and software updates (inference). A typical enterprise deployment in a multi-floor office building might require 20-100 detectors, with hardware plus installation running $10,000-$50,000 per site and annual platform fees of $5,000-$20,000. For a bank with branches in multiple locations, total deployment value per customer could be significant.

## Competitive Landscape

AmberBox operates in an indoor gunshot detection market with several competitors. Banjo (now Fusus, focused more broadly on real-time crime intelligence), Shooter Detection Systems (SDS, now part of Motorola Solutions) with their Guardian system, and various acoustic-only competitors. ShotSpotter/SoundThinking has an indoor product. Motorola Solutions' acquisition of SDS and subsequent integration into its CommandCentral platform is the most significant competitive development — Motorola Solutions has a massive installed base in law enforcement communications and enterprise security, and their full-stack offering (radios, cameras, CAD systems, gunshot detection) is compelling for enterprise and government buyers who want integrated solutions from a single vendor. AmberBox as a standalone specialist must compete on detection quality and false alarm performance, the areas where its tri-factor approach is most differentiated.

## Expansion Path

From the initial enterprise/financial institution positioning, natural expansion includes: school districts (a large and underfunded market with specific legislative mandates for active shooter preparedness), healthcare campuses (hospitals face significant violence risk and have complex indoor environments), government buildings and courthouses, and higher education campuses. Internationally, high-security facilities in markets with similar active shooter concerns (UK, Europe, Australia) represent additional opportunity. Integration with broader physical security platforms (Genetec, Lenel, Software House for access control; Axis, Hanwha for cameras) through API partnerships is important for enterprise adoption. The Response Platform's real-time tracking capability has potential expansion into a broader situational awareness platform that goes beyond gunshot incidents.

## What Is Missing from Public Data

The YC company profile has no named founders, which is unusual and may indicate founder departure or company restructuring since the W16 batch. Team size is listed as unknown. The company is headquartered in Bermuda, which is atypical for a US-focused physical security company and may reflect tax structure or co-founder location. The competitive response to Motorola Solutions/SDS integration is not addressed publicly. Customer count, ARR, and deployment footprint are not disclosed — given the company has been operating since 2015, it should have meaningful deployments if the product is functional. The status of any government or law enforcement certifications beyond E911 is not discussed.

## Founder Interview Questions

1. AmberBox has been operating since 2015. Can you share the current deployment footprint — how many buildings, how many detectors, and what is your ARR or recurring revenue?
2. Motorola Solutions acquired Shooter Detection Systems and integrated indoor gunshot detection into its CommandCentral platform. How do you compete with a full-stack public safety vendor that already has relationships with enterprise security teams and law enforcement?
3. The tri-factor authentication (percussion, audio, infrared) is the core differentiator. Can you provide actual false positive rate data — incidents per 1,000 detector-hours or similar — from real deployments?
4. Your banking customer is referenced as a testimonial. How many financial institution customers have you deployed to, and what is the typical deployment scope per bank (headquarters only, all branches)?
5. The company is incorporated in Bermuda. What is the operational structure — where is the team located, and what does the leadership look like post-founding?
6. Schools represent an enormous and highly motivated market for active shooter preparedness. Are you pursuing the school market, and if not, why not?
7. What is the typical sales cycle length for a new enterprise customer, and what is the primary channel — direct sales, security integrators, or both?
8. E911 certification is a significant technical and regulatory achievement. How many law enforcement agencies and 911 dispatch centers are certified to receive AmberBox alerts directly?
9. Your system provides real-time tracking of "perpetrator movement" — how does this work technically after initial detection? Are you inferring movement from sequential detector activations?
10. What would it take to deploy AmberBox at school district scale — hundreds or thousands of buildings with lower per-site budgets? Have you adapted the product or pricing for the school market?
