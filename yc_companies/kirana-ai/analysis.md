# Kirana AI -- VC Investment Memo

**Company:** Kirana AI
**Batch:** YC P25 (Spring 2025)
**Stage:** Pre-seed / Active
**Location:** New York City, NY
**Team Size:** 2
**Founded:** 2025
**Website:** https://kirana-ai.com

---

## 1. Industry Reality and Underlying Pain

Independent grocery and convenience stores operate with almost no formal management infrastructure. A typical owner-operated grocery runs on intuition, personal relationships with distributors, and the memory of whoever is behind the counter. Margins are razor-thin -- 1-3% net in grocery -- and the owner is typically present 60-80 hours per week substituting their own time for management systems.

The operational problems are predictable and severe. Theft (shrinkage) typically runs 1-2% of revenue, representing 50-100% of net profit at a 2% margin store. Workplace safety incidents expose owners to personal liability. Inconsistent customer service quality erodes the repeat business that small stores depend on. Ordering inefficiencies -- over-ordering perishables, stockouts on high-velocity items -- directly affect revenue and waste.

Physical store management has received a fraction of the software investment that ecommerce has attracted, despite representing the majority of global retail volume. The independent grocery segment in particular has been overlooked by enterprise retail tech vendors (which target large chains) and by consumer apps (which target shoppers, not operators). The result is that a bodega owner in Brooklyn is managing a complex multi-variable operational environment with no software support whatsoever.

## 2. Why This Problem Deserves a Company Now

Computer vision has matured to the point where a single on-premise GPU can monitor an entire store environment in real time, identify theft in progress, detect safety hazards, and assess customer service quality -- tasks that previously required either expensive staffed security or extensive human review of recorded footage after the fact.

The cost curve for compute has also shifted favorably. An on-premise GPU deployment that would have cost $20,000+ in hardware five years ago is now achievable for a fraction of that cost, making the unit economics viable for small retailers who previously could not afford loss prevention technology.

Organized retail crime has increased the urgency -- retail theft has become a material political and operational issue for small retailers who lack the resources to address it the way large chains can. Post-COVID labor economics have tightened, with store owners facing higher wages and greater difficulty staffing. And AI vision models are now deployable at the edge, removing latency constraints and addressing the data privacy concerns that make store operators reluctant to send live footage to cloud servers.

Kirana AI's founders bring 100 years of family experience in grocery store ownership and operations -- a rare combination of domain expertise and technical capability that is difficult for a purely software-background team to replicate.

## 3. What Customers Did Before

Small independent grocery operators had essentially no technology addressing their core operational pain. Basic CCTV with DVR recording was reviewed manually only after a theft incident was suspected -- reactive, not preventive. Manual inventory counts to catch shrinkage were typically weekly or monthly, by which point product was already gone. Owner presence served as the primary loss prevention mechanism. Insurance claims functioned as the de facto response to theft rather than prevention. No formal safety monitoring existed. Ordering was based on gut feel from distributor reps who visited weekly, with no demand signal analysis.

The dominant paradigm is reactive: discover the problem after it has occurred, rather than prevent or immediately address it. Kirana AI's on-premise AI manager is a proactive system, which represents a genuine category shift.

## 4. Product Mechanics

Kirana AI's initial product is an on-premise GPU unit that physically installs in the store and connects to existing or new camera infrastructure. The system operates 24/7 and performs three primary functions.

Theft Detection: Real-time computer vision analysis of in-store footage to identify theft behaviors -- concealment, switching price tags, walk-outs -- and alert store operators immediately. Unlike after-the-fact DVR review, this is a live intervention capability.

Workplace Health and Safety Monitoring: Identifies safety hazards (slip risks, blocked aisles, improper lifting, unauthorized access to restricted areas) in real time, enabling immediate correction before an incident occurs. This has direct insurance and liability implications for operators.

Customer Service Optimization: Monitors customer wait times, staffing levels relative to foot traffic, and staff behavior indicators to help operators understand and improve customer experience without requiring constant owner presence.

Planned future capability: Integration with POS and ordering systems to automate demand forecasting, purchase order generation, pricing decisions, and assortment recommendations. This would transform the product from a monitoring system into a full store management platform.

The on-premise architecture is a deliberate design choice: footage stays on-site, addressing privacy concerns and reducing latency. The GPU handles inference locally; cloud connectivity is used only for management dashboards and alerts.

## 5. Key Wedge and Differentiation

The wedge is theft detection and loss prevention, because this is the highest-urgency, most quantifiable pain point for a small grocery operator. A 1% reduction in shrinkage at a store doing $2M in annual revenue is $20,000 -- a meaningful fraction of net profit at a 2% margin. That makes the ROI conversation straightforward.

The differentiation has two components. Domain authenticity: Kirana AI's founders claim 100 years of family experience owning and operating grocery stores. This is not a software team that has interviewed store owners -- it is a team that has lived the problem. That depth of operational knowledge enables better product decisions and drives initial customer trust. Full-stack vision: by starting with on-premise vision and planning to layer in POS and ordering integration, Kirana AI is building toward a complete AI store manager rather than a narrow loss prevention tool.

## 6. Customer Profile

Primary ICP: Independent grocery and convenience store owners in urban and suburban markets. Store revenue typically $1M-$5M annually. Owner-operated or family-operated. The owner is the decision-maker and economic buyer. Pain points are theft, safety liability, and the inability to be physically present at all times.

Expansion ICP: Small-format chains (3-10 locations) where the owner has partially delegated daily operations to managers and needs visibility across multiple locations. Franchised convenience stores where the franchise operator owns multiple units.

Geographic concentration: Initial focus is likely New York City, where the team is based, and other dense urban markets with high concentrations of independent grocery operators.

## 7. Business Model and Pricing

The on-premise hardware model creates a natural bundled hardware plus software plus monitoring subscription structure. Hardware (an on-premise GPU unit) would be sold or leased at a margin. A software subscription covering the AI monitoring capabilities, alert system, and dashboard would likely run $200-$500/month for a single-store operator. Installation and onboarding services would be either self-service or professionally installed at a one-time fee.

This model creates recurring revenue on top of a one-time hardware transaction, and hardware installation creates natural switching costs -- a customer who has run cable and mounted cameras to support the Kirana AI system has a meaningful cost to switch to a competitor.

As POS and ordering integrations roll out, there is an opportunity to charge for additional agent capabilities at a higher subscription tier.

## 8. Competitive Landscape

Verkada is an enterprise-grade cloud video security platform but is priced for enterprise, not independent retailers, and has no grocery-specific AI. Samsara offers fleet and site monitoring with strong SMB sales but focuses on logistics and industrial rather than retail. Focal Systems builds shelf-monitoring computer vision for grocers but targets larger chain customers and focuses specifically on shelf availability. Legacy checkpoint systems and EAS tags address a narrow slice of loss prevention (tagged merchandise) without an intelligence layer. Loss prevention consultants offer domain expertise but are human services, not scalable software.

The competitive gap is specifically in the intersection of: small independent retail operator, full-store AI intelligence (not just one task), and on-premise deployment with grocery-specific training data. No current market leader occupies this exact position.

## 9. Expansion Path

Phase 1 (current): Theft detection plus safety monitoring via on-premise computer vision. Single-store operators in NYC. Prove ROI quantitatively through measurable shrinkage reduction and incident prevention.

Phase 2: POS integration to add demand-signal visibility. Automated ordering recommendations. Pricing optimization based on velocity data. Transform from monitoring tool to management tool.

Phase 3: Multi-location operators. Centralized management dashboard for chain operators. Staff scheduling optimization driven by foot traffic predictions.

International opportunity: The kirana concept directly maps to the estimated 12 million kirana stores in India, plus similar small-format retail in Southeast Asia, Africa, and Latin America. These markets are even more underserved by technology and have even larger aggregate shrinkage problems.

Platform play: As the store operating system, Kirana AI could become the data layer connecting the store operator to suppliers, insurers (lower premiums for monitored stores), and financial services (lending based on POS-verified revenue).

## 10. What Is Missing from Public Data

- Number of paying customers and revenue -- the company is very early (founded 2025, 2-person team)
- Hardware cost and unit economics -- what does the GPU unit cost, what does installation cost, and what is the payback period?
- Actual theft reduction data from deployed stores -- the core ROI claim needs empirical support
- False positive rate for theft alerts -- a system that generates too many false alerts will be ignored or cause customer complaints
- Technical details of the computer vision models -- proprietary training on grocery-specific data, or fine-tuned from off-the-shelf models?
- What 100 years of family experience translates to operationally -- how many stores, what size, in what markets?
- The regulatory and privacy landscape for in-store surveillance in target markets (particularly NYC retail employee privacy rules)
- How the company plans to scale hardware deployment beyond a handful of stores without significant logistics infrastructure

## 11. Founder Interview Questions

1. You mention 100 years of family experience in grocery stores -- can you be specific? How many stores has your family operated, in what markets, and what are the two or three operational problems you saw your family struggle with most that you are directly addressing with Kirana AI?

2. Walk me through a specific theft incident that your system detected and prevented (or would have prevented) in a deployed store. What did the computer vision see, what alert was generated, and what action did the store operator take?

3. Your website was returning a 404 Azure error at time of analysis. What is the current state of your go-to-market infrastructure, and how are you acquiring your first customers?

4. On-premise GPU deployment means you have a hardware logistics challenge at scale -- someone has to ship, install, and maintain physical hardware in hundreds or thousands of small stores. What is your installation model, and what do the unit economics look like including hardware and installation cost?

5. The false positive problem in theft detection is significant -- if your system flags innocent customer behavior as theft, operators stop trusting it. What is your current false positive rate, and how are you training and improving the model to reduce it?

6. New York City has increasingly active regulation around surveillance technology in retail and commercial settings. Have you engaged with legal counsel on the compliance requirements for deploying AI surveillance in NYC stores, and how does that affect your product design?

7. Your roadmap includes POS and ordering data integrations. What does that integration path look like technically -- are you building connectors to specific POS systems, or taking a different approach?

8. Kirana stores in India represent a potentially massive market, and your brand name signals awareness of that opportunity. What is your sequencing -- prove the model in the US first and then expand, or are you already running pilots internationally?

9. Your co-founder Prateek was an SWE at Optiver, a quantitative trading firm. How does that background translate to computer vision for retail? What are the specific technical problems in this domain that his background helps solve?

10. A grocery chain with 50 locations approaches you. They want all 50 stores on Kirana AI within 6 months. Walk me through the delivery, support, and operational challenges that deal would create for a 2-person team, and what you would need to put in place to execute it.
