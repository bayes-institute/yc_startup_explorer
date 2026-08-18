# Avocado — VC Analyst Investment Memo

**YC Batch:** W21 (Winter 2021) | **Location:** San Francisco, CA | **Category:** Restaurant Tech / AI-Native POS
**Team:** 4 | **Founded:** 2020 | **Website:** avocadopos.com
**Data Confidence:** Low — website crawled but only a brief description was captured; primary content from YC profile; no pricing, customer names, or feature details available from public data

---

## Industry Reality and Underlying Pain

Restaurant point-of-sale systems are among the most entrenched legacy software categories in all of B2B software. Toast, Square for Restaurants, Lightspeed, and Clover together serve hundreds of thousands of restaurants with systems that are, at their core, digital cash registers with order routing and basic reporting features. The restaurant operator experience with these systems is characterized by fragmentation — different systems for POS, kitchen display (KDS), online ordering, kiosk ordering, payroll, and inventory management — and by the complete absence of intelligent automation for the hundreds of small decisions and tasks that operators face daily.

The mental overhead of running a restaurant is underestimated by people who have not done it. Menu changes — adding a new item, changing a price, disabling a sold-out item, adjusting a modifier option — require navigating deep menu structures in the POS backend. Checking sales performance requires pulling reports and interpreting them. Understanding whether a price change increased or decreased profitability requires cross-referencing sales data with cost data. Responding to online order platform issues requires switching between platforms. None of this is automated or intelligent — it is all manual navigation by the operator or a manager, pulling them away from the floor at moments when customer experience is deteriorating.

The kitchen display system (KDS) is a particular frustration point. The KDS is the screen in the kitchen that tells cooks what orders are pending, in what priority, with what modifications. Coordinating the KDS with the front-of-house POS, with online ordering platforms, with kiosk ordering (if present) — so that all order sources flow into a single kitchen view — is a persistent integration problem that many restaurants solve through jerry-rigged workarounds (dedicated tablets for each ordering platform, a staff member who manually enters online orders into the POS).

## Why This Problem Deserves a Company Now

The AI-native POS opportunity is driven by two converging forces. First, voice and text interfaces for controlling software have reached the quality threshold where a restaurant operator can describe what they want to do in natural language and have the system execute it correctly. "Change the price of the chicken sandwich to $14.99" as a voice command to an AI system that controls the POS is a qualitatively better experience than navigating three screens of POS menus to accomplish the same result. "What were my top 5 items by revenue last Tuesday compared to the Tuesday before?" as a text query to a POS AI is a qualitatively better experience than pulling a sales report, filtering by date, and manually comparing numbers.

Second, the restaurant technology market has been structurally disrupted by the pandemic and is experiencing significant platform-level uncertainty. Toast's public offering, Square's restaurant expansion, and the ongoing consolidation of POS, ordering, and payments create an opening for a platform that reimagines the architecture from scratch — not by adding AI features to a legacy POS, but by building the POS around an AI agent from the first line of code.

Nick Evans' background as co-founder and former CEO of Tile (the Bluetooth tracker company) is relevant in unexpected ways. Tile was a hardware-plus-software consumer product at significant scale — tens of millions of devices, a subscription service, a user base with high churn risk. Managing this product required exactly the operational complexity analysis that an AI-native POS would need to address for restaurant operators. The product sensibility of making complex operations simple for non-technical users is directly applicable.

## What Customers Did Before

Restaurant operators managed their technology stack through a combination of disconnected systems, manual processes, and tolerance for the inefficiency created by fragmentation. A typical small restaurant (1 to 5 locations) might use Toast for POS (including basic KDS), Olo or DoorDash Tablet for online orders (not integrated into the POS KDS), Square or Clover for payment terminals (redundant to the POS), and Quickbooks or Restaurant365 for accounting. Each system has its own login, its own support number, and its own reporting — none of which speak to each other automatically.

Menu changes and pricing decisions were made through phone calls with the POS vendor's support team, manual navigation of the POS admin interface, or (for operators with tech-savvy staff) direct configuration in the backend. The idea that an operator could simply say "make the burger $2 more expensive" and have it propagate immediately to all ordering channels — POS, kiosk, online — was not possible before an AI-native system that controls all channels from a single data model.

## Product Mechanics

Based on the YC profile description, Avocado is a unified platform that combines POS, KDS, kiosks, and online ordering with an AI agent that serves as the operator interface. The AI agent can understand voice or text commands and take action across all platform components — changing menus, generating reports, adjusting pricing, optimizing operations.

The "just ask" interaction model is the core product philosophy. Instead of training restaurant staff to navigate multiple software systems with different UIs and permission models, the operator interacts with the AI agent in natural language, and the agent translates intent into actions across all platform components. This is meaningful for restaurant operators because: (1) staff turnover in restaurants is extremely high (100%+ annual turnover is common), meaning training staff on new software interfaces is a recurring cost, and (2) operators often have limited technology fluency and are more comfortable with natural language interfaces than with graphical navigation.

The unified platform approach — one system for POS, KDS, kiosks, and online ordering — eliminates the integration complexity that plagues multi-vendor restaurant tech stacks. When all order sources flow into a single platform with a single data model, the KDS display is automatically synchronized, the sales reporting covers all channels, and the AI can reason about the operation as a whole rather than being limited to data from a single component.

## Key Wedge and Differentiation

The key wedge is the AI-native architecture — the system is designed from the ground up around an AI agent as the operator interface, rather than being a legacy POS with an AI feature bolted on. This architectural difference matters because it determines what the AI has access to: an AI agent that is built on top of a legacy POS can only do what the legacy POS API allows; an AI agent that is the POS has access to the full data model and can take any action the system supports.

The competitive advantage claim is that restaurant operators can control everything with voice or text commands. The breadth of what this covers — "want to change your menu, check your sales, or optimize pricing? Just ask" — is expansive and suggests the AI has deep integration across all platform functions.

Nick Evans' specific credential as co-founder of Tile is a quality signal for hardware-plus-software product development. Tile shipped consumer hardware at scale and maintained a software platform alongside it — the two-sided product management challenge is similar to a POS company that must maintain both the hardware (POS terminals, KDS screens) and the software (cloud platform, mobile ordering) simultaneously.

## Customer Profile

The target customer is a small to mid-sized restaurant or food service business: food trucks, cafes, quick-service restaurants, and casual dining establishments with one to ten locations. This is the segment most likely to benefit from the simplicity of the unified AI-native platform — they lack dedicated IT staff, have high employee turnover, and are most burdened by the complexity of managing fragmented systems.

The buyer is the restaurant owner or operator — a highly practical, time-constrained decision-maker who evaluates technology on the basis of whether it makes their life easier and whether it justifies the switching cost from their current POS system. The switching cost in restaurant POS is meaningful: staff retraining, potential downtime during migration, and the psychological inertia of a system that is "working well enough." An AI-native POS needs to be substantially better, not marginally better, to justify the switching cost.

## Business Model and Pricing

No pricing is confirmed from the crawled content. Restaurant POS pricing typically includes hardware costs (the POS terminal, KDS display, card reader) plus a monthly software subscription. Toast charges $0 to $165 per month for software depending on features, plus 2.99% plus $0.15 per transaction for payment processing. Square for Restaurants is similarly priced. An AI-native POS with significantly more capability might command a premium of 20 to 50% over legacy POS pricing, but this is speculative (inference). The payments layer — processing restaurant transactions — is typically the highest-margin revenue stream in restaurant POS and would be an important component of Avocado's business model.

## Competitive Landscape

The restaurant POS market is dominated by Toast ($1.1 billion in revenue as of 2023), Square (through Square for Restaurants), Lightspeed, and Clover (from Fiserv). All of these companies are adding AI features to their existing platforms — Toast has announced AI-driven analytics and suggested menu optimization; Square has added AI-assisted menu building. None of these companies has a fully AI-native architecture where the AI agent is the primary operator interface.

The competitive dynamic is classic disruption theory: incumbents are adding AI features to existing systems while Avocado is building AI into the foundation. If the AI-native architecture produces meaningfully better operator experience for the use cases restaurant owners care about most (quick menu changes, easy reporting, 24/7 intelligent assistance), the incumbent AI features may feel like table stakes by comparison. If the AI-native features are not materially better than incumbent add-ons, Avocado faces the standard challenger problem against established platforms with large installed bases and channel relationships.

## Expansion Path

The most natural expansion is from food-service customers to other retail and hospitality categories that use point-of-sale systems: coffee shops and bakeries (already in the target market), retail boutiques, and hotel F&B operations. The AI agent approach is applicable to any POS environment where operators want to control operations through natural language.

A second expansion is into the payments layer — building out full payment processing infrastructure rather than relying on a third-party processor. Payment processing margins (typically 20 to 30 basis points of every transaction) are the highest-margin revenue stream in the POS business, and controlling payment processing creates a data and financial advantage over competitors that rely on integrated payment partners.

## What Is Missing from Public Data

The website was effectively uncrawled beyond a brief description. There are no customer names, no case studies, no pricing, no feature details beyond the YC profile description, and no indication of commercial traction. The team of four people is very small for a company attempting to build a unified POS plus KDS plus kiosks plus online ordering plus AI platform. How that headcount is allocated between hardware, software, sales, and operations is entirely unclear. Whether Avocado has paying customers and what the product looks like in production is unknown from public data.

## Founder Interview Questions

1. Restaurant POS is a hardware-plus-software product that requires physical installation, staff training, and ongoing hardware support. How are you delivering and supporting the hardware component with a team of four people?

2. Toast, Square, and Lightspeed are all adding AI features to their existing systems. What specifically about your AI-native architecture enables capabilities that their AI add-ons cannot match, and what is the most compelling specific demonstration you can show?

3. Do you have paying customers? If so, how many locations are live on Avocado, and what has the migration experience looked like for operators switching from Toast or Square?

4. Nick Evans co-founded Tile, which operates in a very different market. How does the Tile experience specifically inform decisions you are making at Avocado, and what have you found to be most different about the restaurant market?

5. Restaurant operators cite POS switching cost as a major barrier to adoption. What is your switching process — how do you migrate a restaurant from their existing POS to Avocado, and how long does a typical migration take?

6. Online ordering platforms (DoorDash, Uber Eats, Grubhub) have their own ordering systems that typically require a separate tablet in the kitchen. Does Avocado aggregate these third-party platform orders into your unified KDS, and how is that integration maintained?

7. What is your pricing model, and how does it compare to Toast's pricing for a similar restaurant?

8. The restaurant industry has one of the highest failure rates of any business category — approximately 60% of restaurants fail in their first year. How does this affect your customer success strategy and your churn assumptions?

9. Restaurant operators are not early adopters of new technology — they adopt when the status quo becomes painful enough and the new solution is proven. What is your strategy for building the customer base and case studies necessary to convince the next wave of adopters?

10. What is your current ARR or monthly revenue, and how has it grown over the last six months?
