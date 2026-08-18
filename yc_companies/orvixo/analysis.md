# Investment Memo: Orvixo

**Batch:** YC S26
**Category:** AI / Manufacturing / Enterprise SaaS
**Stage:** Pre-launch / Seed (YC S26, founded 2026)
**Team Size:** 2
**Founded:** 2026
**Website:** https://www.orvixo.ai/
**Location:** London, United Kingdom

---

## 1. Industry Reality and Underlying Pain

Manufacturing planning and scheduling is one of the most economically consequential processes in the global economy, and it is still done primarily with spreadsheets, whiteboards, and gut feel.

A factory has a production planning problem that is genuinely hard: on any given day, it must decide which orders to run, in what sequence, on which machines, with which operators, given current material availability, equipment status, customer delivery commitments, and capacity constraints. The number of possible schedules is astronomically large. The constraints are complex, interacting, and frequently change -- a machine breaks, a material delivery is delayed, a customer calls with a rush order. The implicit knowledge of experienced planners (which products run well together to minimize changeovers, which customers need the most protection on delivery, how to handle overtime authorization) is embedded in people, not systems.

Existing solutions have failed to solve this. Enterprise Resource Planning systems -- SAP, Oracle, Epicor -- have basic planning modules (MRP) that calculate what to produce based on demand and inventory but do not optimize production sequences. Advanced Planning and Scheduling (APS) systems -- Kinaxis, o9 Solutions, DELMIA Ortems, Preactor -- were built to optimize schedules, but they are expensive ($500,000-$5M+ implementations), slow to implement (12-24 months), rigid in their constraint modeling, and cannot easily absorb a factory tacit planner knowledge. When a machine breaks or a rush order arrives, APS systems require manual intervention.

The result: most mid-market manufacturers -- factories with $10M-$200M in annual revenue operating in precision machining, plastic moulding, metal fabrication, or complex assembly -- have APS-sized problems but cannot afford APS-scale implementations. They plan on Excel, modify the plan manually throughout the day, and leave enormous efficiency value on the table.

---

## 2. Why This Problem Deserves a Company Now

Two developments make 2025-2027 the right window for AI-native manufacturing planning.

First, AI optimization algorithms have reached sufficient power and flexibility to model complex factory constraints at production-relevant speed. Traditional APS tools used rule-based constraint modeling requiring extensive manual parameterization by consultants. AI-native systems can learn a factory real operating rules from historical data and planner behavior, building a constraint model that reflects how the factory actually works rather than how it should theoretically work. This reduces implementation time and improves schedule quality.

Second, the market of mid-market manufacturers is underserved in a way that is worsening. Large manufacturers have invested in legacy APS at significant cost. Small manufacturers typically have simple enough operations that ERP planning modules suffice. The mid-market manufacturer with complex operations but insufficient scale to justify a multi-million dollar APS investment has been left without viable options. There are approximately 250,000 manufacturing facilities in the US and UK alone that fall in this profile.

---

## 3. What Customers Did Before

Spreadsheet planning: Excel-based production schedules built and maintained manually by a planning team. Most factories have a dedicated planner or small planning team (1-3 people) whose primary job is maintaining and updating the schedule. When conditions change, they spend hours manually re-sequencing.

ERP planning modules (SAP Business One, Epicor, IFS, Infor): These systems calculate material requirements (MRP) and rough-cut capacity planning but do not produce optimized production sequences. Planners still build the actual schedule on top of ERP output.

Legacy APS tools (Preactor/Opcenter, Siemens Tecnomatix, Infor CloudSuite): These exist specifically to solve the scheduling problem, but the implementation cost ($200,000-$1M+) and timeline (6-18 months) is prohibitive for mid-market manufacturers.

Manual rescheduling: When a machine breaks or a rush order arrives, planners at most mid-market factories solve it manually. Someone walks the shop floor, talks to the team leads, and makes phone calls. This takes hours and results in suboptimal decisions made under time pressure.

---

## 4. Product Mechanics

Orvixo builds AI-powered production planning and scheduling systems that model how each specific factory actually operates, generate optimal schedules, and replan automatically when conditions change.

The factory modeling layer: Orvixo first step with each customer is building a model of that factory real constraints and operating rules -- not just physical constraints (which machines can run which products, cycle times, changeover times) but also the implicit rules that experienced planners apply (which customer orders get priority, how overtime is authorized, which machine sequences minimize quality defects).

The scheduling engine: Using AI and optimization algorithms, Orvixo generates production schedules that optimize across the factory stated objectives -- typically a combination of on-time delivery, machine utilization, changeover minimization, and inventory reduction.

Planner-in-the-loop design: Orvixo positions planners as controllers who review and approve schedules rather than builders who create them from scratch. Planners can adjust and override the AI recommendations, preserving the human judgment layer while dramatically reducing the time spent on initial schedule construction.

Reactive replanning: When conditions change (machine breakdown, rush order, material delay, operator absence), Orvixo replans the schedule instantly, presenting the planner with an updated recommendation. This replaces the hours-long manual rescheduling process with a near-instantaneous update.

Scenario testing: Before committing to a decision (accepting a rush order, approving overtime, changing a customer delivery commitment), planners can run scenarios in Orvixo to see the downstream impact on the rest of the schedule.

Target verticals: Precision machining, plastic moulding, metal fabrication, and complex assembly -- all job-shop or make-to-order environments where scheduling complexity is highest.

---

## 5. Key Wedge and Differentiation

Orvixo wedge is factory-specific model building combined with AI-native replanning -- the combination that legacy APS tools fail to deliver.

The factory-specificity argument: Every factory operates differently, even factories making the same products with the same equipment. The scheduling rules that a planner in a precision machining shop uses are built up over years of specific operational experience -- they are not generalizable rules that a generic APS can encode. Orvixo claim is that it can capture and formalize this implicit knowledge in a way that preserves the planner expertise and makes it scalable.

Real-time replanning as a killer feature: The most acute pain in factory scheduling is not the initial schedule -- it is what happens when the initial schedule breaks (which it does, every day). A system that replans instantly when a machine breaks and presents the planner with an updated recommendation transforms a 3-hour emergency into a 5-minute review. This is the moment where the ROI of the product is most visible.

Mid-market focus: By targeting factories that are too complex for spreadsheet planning and too cost-sensitive for legacy APS, Orvixo is fishing in a pond that established vendors have largely ignored. This reduces direct competitive pressure from Kinaxis and o9.

---

## 6. Customer Profile

Target customer: Mid-market manufacturers in precision machining, plastic moulding, metal fabrication, and complex assembly with 50-500 employees, $10M-$200M annual revenue, and job-shop or make-to-order production environments. These factories have planning complexity that exceeds what spreadsheets handle well, but insufficient scale to justify a Kinaxis or o9 implementation.

The economic buyer is typically the operations director, VP of operations, or plant manager. The user is the production planner or planning team. The champion is often the planner who is most directly suffering from the current state -- spending 20+ hours per week manually scheduling and rescheduling.

UK and European manufacturers represent the immediate go-to-market given the London base, with North American expansion likely following initial traction.

---

## 7. Business Model and Pricing

Orvixo has not disclosed pricing publicly. The comparable market context:

Legacy APS tools: $50,000-$500,000 annual license plus implementation costs often exceeding the software price. This is the price level that excludes mid-market manufacturers.

Modern AI-native industrial SaaS: Typically priced at $20,000-$100,000/year per site, implemented over weeks rather than months. This is the price point Orvixo needs to occupy.

The value-based pricing case: A 5% improvement in on-time delivery at a $50M revenue manufacturer could represent $500,000-$1M in avoided penalties and retained customer relationships annually. A 10% reduction in changeover waste in a machining shop could save $200,000-$500,000 in direct costs. These figures support $30,000-$80,000 annual software contracts.

---

## 8. Competitive Landscape

Kinaxis (Ottawa, public, $600M+ revenue): Enterprise supply chain planning and APS. Focused on automotive, high-tech, pharma large manufacturers. Too expensive and complex for mid-market.

o9 Solutions (Dallas, private, $300M+ revenue): AI-native supply chain planning. Recently expanded into production scheduling. More modern technology than Kinaxis but still enterprise-focused.

DELMIA Ortems (Dassault Systemes): APS specifically for manufacturing scheduling. Strong in European manufacturing. Legacy architecture.

Preactor / Opcenter (Siemens): Production scheduling and APS, particularly strong in UK/European mid-market manufacturing. Siemens acquired Preactor, a UK-based scheduling tool historically strong in exactly Orvixo target segments. This is likely the most direct incumbent.

Aera Technology: AI-native supply chain decision automation. Enterprise focus, higher up the planning hierarchy (S&OP level) rather than shop-floor scheduling.

The structural gap: No well-capitalized, modern AI-native scheduling tool specifically serves the UK/European mid-market job-shop manufacturing segment.

---

## 9. Expansion Path

Near-term: Land first 5-10 paying customers in UK precision machining and metal fabrication. Build case studies that quantify on-time delivery improvement and planning time reduction -- these metrics are the universal currency of manufacturing software sales.

Medium-term: Expand vertically into plastic moulding and complex assembly, then geographically into Continental Europe (Germany, Netherlands, Scandinavia) and eventually North America. Add ERP integrations (SAP Business One, Epicor, Sage Manufacturing) since most customers will have an existing ERP that must be the source of truth.

Long-term: Move up the planning stack from shop-floor scheduling into higher-level capacity planning and S&OP (sales and operations planning), where Kinaxis and o9 play. Alternatively, expand horizontally into adjacent operational areas: quality management, maintenance scheduling, energy optimization.

The platform play: A factory production schedule is the central artifact around which every other operational decision is made. A system that generates and continuously updates the authoritative schedule becomes the operational system of record.

---

## 10. What Is Missing from Public Data

Revenue and customer count: No disclosed metrics. Orvixo is in the YC S26 batch (Summer 2026), suggesting it is at or near pre-revenue stage. No named customers or case studies are publicly available.

Product maturity: The website describes the product vision compellingly but does not disclose whether the system is deployed with live customers, in pilot, or still in development.

Implementation approach: How does Orvixo build the factory-specific model? Is this a software-guided configuration process, an AI-learning-from-historical-data process, or a services-heavy consulting engagement? The answer determines scalability of the go-to-market.

ERP integration status: Manufacturing scheduling tools need to read from ERP (work orders, inventory, demand) and write back to it (schedule confirmations, capacity consumption). What ERP integrations exist today is not disclosed.

Founder team completeness: The public profile shows one named founder (Ethan Phillips, ex-Attio growth, Cambridge Physics MSc). The team size listed is 2, suggesting there is a co-founder not yet publicly profiled. The founding team manufacturing domain expertise is a key diligence question.

Pricing model: No pricing is disclosed. The pricing model (per-site, per-user, per-seat, value-based) will significantly affect the sales motion, deal cycle, and unit economics.

---

## 11. Founder Interview Questions

1. Your website and positioning are compelling, but the YC S26 timing suggests you are very early. How many factories are actively using Orvixo today in a production (not pilot) context, and what do their before-and-after metrics look like on on-time delivery, planning time reduction, and changeover frequency?

2. The factory-specific model is your core differentiation -- you claim to capture each factory unique operating rules, not just generic scheduling logic. Walk me through how this model is built in practice: what data do you ingest, what is the onboarding timeline, and how much human-assisted configuration is required versus AI-learned automation?

3. Preactor (now Siemens Opcenter) has been the dominant UK mid-market manufacturing scheduler for 20 years. Thousands of UK factories use it. What is your specific technical or workflow advantage over Opcenter, and what does the switching conversation look like with a factory that is already Opcenter-licensed?

4. The planning problem in manufacturing is fundamentally about trust. Planners have built careers on their scheduling judgment. When Orvixo recommended schedule conflicts with what an experienced planner would intuitively do, how does the system explain its reasoning, and how do you handle the relationship between AI optimization and planner expertise?

5. Your team of 2 has backgrounds in growth (Attio) and physics/quantum computing (Cambridge). Manufacturing domain expertise -- understanding changeover matrices, OEE, SMED, constraint theory -- is typically a prerequisite for selling to operations directors. How are you building this credibility, and do you have manufacturing advisors or co-founders with factory floor experience?

6. The reactive replanning feature is your strongest selling point for daily operations. What is the actual replanning latency -- when a machine goes down, how long does it take Orvixo to generate a revised schedule for the planner to review? And how does the quality of emergency replans compare to what an experienced planner would produce?

7. What ERP systems are your target customers running, and what is your current integration status with the top 3 (likely SAP Business One, Epicor, and Sage Manufacturing in the UK mid-market)? Does Orvixo require ERP integration to function, or can it operate standalone with manual work order input?

8. Manufacturing software sales cycles are notoriously long -- factories are risk-averse about operational changes, and decisions often require sign-off from operations directors, CFOs, and sometimes boards. What is your average deal cycle from first conversation to contract signature, and what is your strategy for accelerating it?

9. The Attio growth background suggests a strong go-to-market orientation. What is your current customer acquisition strategy for UK manufacturers -- inbound, outbound to specific verticals, partnerships with ERP vendors, manufacturing trade shows? What is your CAC at this stage?

10. What does the 24-month roadmap look like? Specifically: how many logos are you targeting, what ARR do you need to reach to support a Series A, and which product capabilities (ERP integrations, additional verticals, S&OP expansion) are necessary for that fundraise?
