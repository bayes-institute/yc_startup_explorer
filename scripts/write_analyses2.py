#!/usr/bin/env python3
import os

BASE = r"C:\Users\udassag\OneDrive - MSCI Office 365\Desktop\yc\yc_companies"

analyses = {}

analyses["akiflow"] = """# Akiflow — VC Analyst Investment Memo

**YC Batch:** S20 | **Location:** Spain | **Category:** Productivity / Task Management / AI
**Team:** 18 (Nunzio Martinello, CEO; Sebastiano Favaro, CTO) | **Founded:** 2020 | **Website:** https://akiflow.com
**Data Confidence:** Medium — Website crawled with feature descriptions and positioning language visible; specific pricing not captured but user count (100,000+) is confirmed.

---

## Industry Reality and Underlying Pain

The modern knowledge worker lives inside a coordination problem of their own making. Tasks arrive from Slack, email, Asana, Jira, Notion, Linear, and a dozen other tools. Meetings consume half the working day in fragmented 30-minute blocks. The to-do list grows faster than it shrinks. Every planning system — Getting Things Done, time blocking, the Eisenhower matrix, Weekly Reviews — requires a human to manually maintain the infrastructure of their own productivity, which is itself a significant time cost.

The specific pain point Akiflow targets is the gap between task capture (which most productivity tools do well) and time allocation (which almost none do). A task sitting in an Asana project has no time commitment attached to it. A meeting on Google Calendar has no associated task list. When a founder or operator sits down on Monday morning and asks "what should I work on today?" the answer requires integrating information from multiple systems that do not speak to each other — and most people resolve this integration problem by keeping a manual running list in a note, a whiteboard, or in their head. This is the workflow that Akiflow targets: the coordination layer between scattered tasks and the actual calendar.

The problem is worst for exactly the people who are most capable of benefiting from a solution: founders, operators, and senior individual contributors who have the most demands on their attention and the least tolerance for wasted cognitive overhead. A founder managing five concurrent priorities across multiple tools and a calendar full of investor meetings has both the most to gain from automated coordination and the least time to implement a complex productivity system manually.

## Why This Problem Deserves a Company Now

The proliferation of SaaS tools has made the coordination problem dramatically worse over the past decade. The average knowledge worker now uses between eight and fifteen different software tools daily, each with its own task lists, notifications, and priority signals. No single tool has achieved the cross-platform aggregation necessary to provide a unified view of what matters. The integration problem that Zapier and Make.com address at the data layer has not been addressed at the planning and time-allocation layer.

The AI capability that enables Akiflow's positioning as an "AI-powered" tool is the ability to analyze task volume, calendar density, deadlines, and historical completion patterns to make planning recommendations. Rather than just showing a list of tasks, an AI assistant can ask "do you have time to review the roadmap tomorrow?" and answer based on actual calendar state — the demo interaction featured on the website. This kind of context-aware planning assistance was not practically deployable before large language models became capable of natural language reasoning over structured calendar and task data.

## What Customers Did Before

Before Akiflow, ambitious professionals used one of several imperfect workarounds. Some relied on a single task manager (Todoist, Things, OmniFocus) as their source of truth and manually time-blocked their calendar in Google Calendar or Outlook. Others used a dedicated time-blocking tool like Sunsama or Reclaim.ai. Some maintained their priority list in Notion or a text file updated each morning. The common failure mode across all of these approaches is that they require manual maintenance: dragging tasks onto calendars, updating lists when priorities shift, and re-planning when meetings get added or moved. Akiflow's value proposition is collapsing this multi-tool workflow into a single application that handles both task capture from all sources and time allocation in a unified interface.

## Product Mechanics

The Akiflow platform, based on the crawled website, integrates tasks and calendars into a single unified view. The core workflow is task capture from multiple sources — the website notes "from anywhere - in natural language" and references integration with thousands of apps via Zapier and IFTTT — combined with a calendar interface that allows time-blocking: dragging tasks onto calendar slots to create committed work time. The AI layer adds three capabilities: planning assistance (answering questions about schedule availability and suggesting time for tasks), prioritization (surfacing what needs action now based on deadlines, importance, and available time), and an always-on executive assistant accessible "one message away."

The product appears to run as a desktop application with a unified inbox model — incoming tasks from all connected tools arrive in a single processing queue where the user can schedule, defer, delegate, or complete them. The time-blocking interface sits alongside a traditional calendar view. The AI assistant (described as "one message away") handles natural language queries about scheduling and priority. The integration layer connects to the task and project tools where work items originate — Asana, Jira, Notion, Linear, GitHub — and to the calendar tools where time commitments live — Google Calendar, Outlook.

## Key Wedge and Differentiation

Akiflow's key wedge is the unification of task management and time-blocking in a single application with AI planning assistance. The tools that previously served this need were either task managers (which do not handle calendar scheduling) or calendar tools (which do not aggregate tasks from multiple sources). Akiflow's positioning — "every meeting, every task all in one place" — directly addresses the fragmentation problem.

The specific insight is that time is the only real constraint a knowledge worker manages: tasks compete for finite calendar hours, and the planning decision is always "which of these tasks gets time this week?" By making time allocation (calendar blocking) the central action in the task management workflow, Akiflow creates a forcing function for realistic commitment rather than aspirational lists. The 100,000+ user count suggests the product has found genuine product-market fit with the "ambitious busy professionals and teams" target segment. The Forbes under-30 recognition for CEO Nunzio Martinello and his background scaling a software and performance marketing company suggests domain familiarity with productivity tooling for operators.

## Customer Profile

The stated target customer is "founders, operators, and obsessed doers" — essentially the high-velocity knowledge worker who manages multiple concurrent priorities and has extreme demands on their attention. The website also references "100,000+ of ambitious busy professionals and teams worldwide," confirming a significant global individual user base rather than purely enterprise sales. The buyer and user are typically the same person at the individual plan level; at the team level, the buyer may be a head of operations or Chief of Staff purchasing for a small team.

The Blume Ventures context is relevant here: Akiflow targets the exact archetype of user that is well-represented in startup ecosystems — founders and operators who are acutely aware of their time as a constrained resource and actively seek productivity tools. This user profile has historically been willing to pay for premium tools that demonstrably save time, as Superhuman demonstrated in email.

## Business Model and Pricing

Specific dollar pricing was not visible in the crawled content. Given the 100,000+ user base and the premium positioning targeting founders and operators, a subscription model with individual and team tiers is the expected structure (inference). Comparable premium productivity tools like Superhuman (email) charge $30/month; Sunsama (daily planning) charges $20/month; Cron (calendar) was acquired by Notion. Akiflow's pricing is likely in the $15 to $40/month range for individual plans (inferred), with team/organization pricing at a per-seat rate. The Zapier and IFTTT integration mentions suggest the product is not reliant on its own integration maintenance, which keeps operating costs lower.

## Competitive Landscape

The time-blocking and unified productivity space has attracted several well-funded competitors. Reclaim.ai focuses on AI scheduling and time-blocking with strong Google Calendar integration and has raised venture funding. Sunsama is a daily planning tool with a ritual-based methodology that has found strong word-of-mouth growth among operators. Motion uses AI to automatically schedule tasks within calendar gaps rather than requiring manual time-blocking. Notion Calendar (formerly Cron) has Google Calendar and Notion integration. Fantastical is a premium calendar app for Apple platforms. The specific Akiflow differentiation versus all of these is the breadth of task source integration — connecting to the tools where work actually lives (Jira, Asana, Linear) rather than only to to-do lists the user maintains themselves.

The AI scheduling assistant as a standalone product has also emerged as competitive pressure: Clockwise, Reclaim, and Motion all use machine learning to optimize scheduling. Akiflow's AI layer needs to demonstrate genuinely superior reasoning over calendar and task context rather than simple rule-based scheduling to maintain differentiation.

## Expansion Path

The logical expansion path from individual productivity tool to team coordination layer is well-established — it is how Slack evolved from an individual messaging tool to a team communication platform. Akiflow could expand from individual time-blocking to team capacity planning, where a manager or Chief of Staff can see the aggregate committed time of their team across projects and identify bottlenecks. Adding native integrations with project management tools beyond the Zapier layer, and adding shared planning workflows where task dependencies drive calendar blocking across team members, would move the product from personal productivity to team planning infrastructure. The AI assistant could evolve into a Chief of Staff-level tool that proactively manages the relationship between a leader's priorities and their actual calendar commitments.

## What Is Missing from Public Data

Specific pricing is not disclosed. Revenue and ARR are not public. The team and company plan uptake versus individual plan uptake is unknown — whether Akiflow is growing as a personal productivity tool or as a team tool has significant implications for expansion strategy. Churn rates are not disclosed. The geographic distribution of the 100,000+ user base and whether there are particular markets with outsized penetration are unknown. The competitive retention data — how long users stay on Akiflow versus churning to alternatives — is not public.

## Founder Interview Questions

1. Of your 100,000+ users, what percentage are on paid plans versus free, and what is the monthly revenue per paying user?

2. How does your retention compare between individual users and team users — which segment stays longer, and what drives churn in each?

3. The AI executive assistant is a key differentiator claim. What specific planning tasks can users complete through the AI interface today, and how is usage of that feature trending?

4. You integrate with tools like Asana, Jira, and Linear via Zapier — how do you think about the risk that Asana or Linear adds native time-blocking capabilities and reduces the need for an integration layer?

5. Reclaim.ai and Motion have raised venture funding and compete directly on AI scheduling. What do you see as the specific interaction quality or planning accuracy gap between Akiflow and those products?

6. Your founder background is in performance marketing and software development. How has that experience shaped your customer acquisition approach, and what channels are most efficient for acquiring the "ambitious professional" segment?

7. What is current ARR, and how has it trended over the past 12 months?

8. Teams at high-growth startups are a natural target for expansion from individual productivity tools. How are you thinking about the product evolution from personal to team workflow, and have you already seen organic team adoption from individual users?

9. The S20 batch was five years ago. What was the pivotal product decision or customer insight that generated your current product direction, and when did product-market fit click?

10. You are based in Spain/Bangalore but serving a global user base. What are the operational advantages and disadvantages of your geographic setup for serving the US founder/operator market?
"""

analyses["akkari"] = """# Akkari — VC Analyst Investment Memo

**YC Batch:** P26 | **Location:** San Francisco, CA | **Category:** AI / Customer Operations / Enterprise Software
**Team:** 5 (Jeffrey Byun CEO, Henry A. Lee, Michael Moore, Co-founders) | **Founded:** 2026 | **Website:** https://akkari.io
**Data Confidence:** Medium — Website crawled with product description, use cases, and positioning visible; no pricing or customer data available given very early stage (Spring 2026 batch).

---

## Industry Reality and Underlying Pain

Customer operations — the full lifecycle of managing customer relationships from first sales call through post-sale expansion — is one of the most labor-intensive workflows in any B2B software company. The operational work involved is mundane but critical: capturing every commitment made in a sales call, tracking open support issues across five different communication channels (Slack, email, calls, meetings, Discord), following up on items that fall through the cracks, drafting update emails, creating tickets in Linear or Jira, provisioning access, scheduling meetings, and closing loops that would otherwise remain open indefinitely. This work currently falls to a combination of Account Executives, Customer Success Managers, and Account Managers, all of whom spend significant portions of their time on execution tasks that require judgment but not creativity.

The specific pain point Akkari targets is the signal capture problem. In a typical B2B SaaS company, a customer's commitments, requests, blockers, and expansion signals are scattered across dozens of Slack threads, call recordings, email chains, and meeting notes that no individual person can reliably track simultaneously. A CSM managing 20 accounts has at any given moment hundreds of open loops across those accounts, and the ones that fall through the cracks are precisely the ones that damage NPS, reduce renewal rates, and kill expansion opportunities. The cost of a dropped ball in customer success is disproportionately high — losing a $100,000 ARR customer because no one followed up on a blocker is an extremely expensive failure mode that looks, from the outside, like a people problem but is fundamentally a signal processing problem.

## Why This Problem Deserves a Company Now

The enabling condition is the maturity of large language models capable of reading natural language from unstructured communication channels — Slack threads, call transcripts, email chains — and extracting structured commitments, open items, and risk signals with high enough accuracy to be operationally useful. Prior to 2023, this extraction would have required human review of all communication; post-GPT-4, the cost of processing communication volume at scale is near zero.

The timing is also shaped by the growth of AI-native startups as the primary customer segment. An AI-native startup in 2026 is more likely to operate primarily in Slack rather than email, more likely to use Linear rather than Jira, more likely to have a small, overextended team managing a rapidly growing customer base, and more likely to be open to AI-mediated workflows than a legacy enterprise. Akkari's explicit positioning as "built for AI-native startups" reflects this customer market observation.

The founding team's experience is directly relevant to timing. Jeffrey Byun and Henry A. Lee scaled OrderAhead (acquired by Square) to millions of users and BLADE to $1.2B+ in monthly trading volume. Michael Moore managed a 50-person GTM team and 2,500 contractors at OrderAhead. These are operators who have personally felt the scale at which customer operations breaks down without automation, making them credible founders for this problem.

## What Customers Did Before

Before Akkari, AI-native startups with small GTM teams managed customer operations through a combination of manual CRM hygiene (updating Salesforce or HubSpot after every customer interaction), Slack channel monitoring (someone checking every external Slack channel for open items), and personal follow-up systems that varied by individual CSM. The most sophisticated teams used tools like Gainsight or ChurnZero for customer health scoring, but these tools require clean data inputs that depend on humans consistently logging activity — the exact failure mode these companies experience. Less sophisticated teams used a shared spreadsheet or Notion database of open items. The honest reality is that most sub-50-person B2B SaaS companies manage customer operations through individual memory and judgment, which works adequately at 20 customers and breaks catastrophically at 200.

## Product Mechanics

The Akkari platform, based on the crawled website, operates through a three-step workflow loop. First, it captures signals: Akkari listens to every conversation across customer channels (Slack, calls, meetings, email, Discord) and reads every thread to surface commitments, requests, blockers, issues, risks, and next steps — including implied ones, not just explicit ones. The example shown on the website demonstrates Akkari detecting "ICP fit strong, 9 signals detected" from a sales call.

Second, it prioritizes: Akkari resolves open items against account context and business impact, then decides what needs action now. The example shows "usage spike, 3 blockers pending — Resolve 3 blockers before upsell."

Third, it executes: Akkari does the actual work — drafting replies, creating PRs, provisioning access, updating Linear, scheduling meetings, and staying on top of each loop until it is closed. The examples show specific actions: "draft follow-up email, ready to send" and "Northstar's remaining issues are resolved."

The system operates within Slack as the primary interface, with a bot channel where Akkari surfaces detected signals and proposed actions for human approval. The "Take action with 1-click" framing suggests the human remains in the loop for final approval but is removed from the discovery and drafting steps. The system learns from outcomes: "Akkari learns from every outcome, so each loop runs better than the last."

## Key Wedge and Differentiation

The wedge is the combination of passive signal capture across all communication channels with active execution capability. Most customer success tools require humans to input data (logging calls, updating notes); Akkari eliminates the input step by passively reading all communication. Most automation tools can execute tasks (Zapier can create Linear tickets) but cannot determine which tasks need to be created. Akkari's differentiation is the intelligence layer that connects signal detection to appropriate action selection to execution.

The "AI execution system for companies" framing positions Akkari not as a customer success niche tool but as the execution layer for an entire GTM organization — a much larger market claim. The wedge through customer operations is a deliberate beachhead; the vision is broader operational execution across a company.

The founding team's operational pedigree is a meaningful differentiator in enterprise software sales. A founder who scaled OrderAhead to millions of users and managed 2,500 contractors has personal credibility with the customer success leaders and founders they are selling to that a first-time founder lacks.

## Customer Profile

The stated target is "AI-native startups" — companies in the 10 to 150 headcount range that have a small GTM team managing a growing customer base primarily through Slack-heavy communication. The buyer is the founder (in smaller companies), Head of Customer Success, or Chief Revenue Officer. The daily users would be account executives and customer success managers. The company explicitly targets the Slack-native workflow, which limits the customer profile to companies using Slack as their primary internal and external communication tool. This is a strong fit for AI-native startups but limits expansion into more traditional enterprise customers who operate primarily through email.

## Business Model and Pricing

No pricing is publicly disclosed given the very early stage (Spring 2026 batch). The business model is almost certainly SaaS, likely priced per seat (per CSM or AE user) or per number of accounts managed (inference). Given the automation and execution value — Akkari is potentially replacing or augmenting a significant portion of a CSM's workday — pricing in the range of $500 to $2,000 per seat per month is plausible for enterprise-tier deployment (inferred). The "Request Access" gating on the website suggests the company is in a controlled early-access phase, managing onboarding carefully rather than having open self-serve.

## Competitive Landscape

The customer success and revenue operations automation space has attracted significant investment. Gainsight and ChurnZero are the incumbents in customer health scoring and success playbook automation, but both require significant manual data entry and human workflow management. Gong and Chorus (Zoominfo) provide call intelligence and deal risk signals, but from a revenue intelligence rather than execution perspective. Salesforce's Einstein and HubSpot's AI features add intelligence to CRM but require CRM data to be clean and up-to-date. More recently, Attention.ai, Sybill, and Amplemarket have added AI layers to sales workflows.

The specific gap Akkari targets — cross-channel signal capture combined with active task execution — does not have a clear direct competitor. The closest analogues are general AI agent platforms (Clay, Lindy, Relay.app) that can be configured to watch channels and take actions, but which require significant configuration and lack the customer success domain expertise baked into Akkari's prioritization logic.

## Expansion Path

The logical expansion from customer operations to broader GTM operations is the stated company vision. Once Akkari has captured and executed on all post-sales activity, the natural extension is pre-sales signal capture and execution: monitoring prospect communications, capturing deal risks during the sales cycle, and drafting outreach. Beyond GTM, any workflow where signals are scattered across communication channels and require coordinated execution is a potential expansion vector — engineering escalations, partnership management, investor relations. The "AI execution system for companies" positioning suggests the founders view customer operations as a beachhead rather than the total addressable market.

## What Is Missing from Public Data

The company is in the Spring 2026 batch and is extremely early stage. No customers, revenue, or product performance metrics are publicly available. The technical implementation of cross-channel signal detection — specifically the accuracy of identifying implied commitments versus explicit ones, and the false positive rate — is critical to the product's usability but not evidenced. Whether Akkari has achieved regulatory or contractual permission to access and process Slack messages and call recordings (which often involve customers' private communications) is a compliance question not addressed publicly. The specific integration depth with Slack, Linear, GitHub, and other execution targets is not detailed.

## Founder Interview Questions

1. What is your current customer count and ARR, and how many accounts are live on Akkari processing real customer communications?

2. The signal capture accuracy is critical — what is the false positive rate for identifying "commitments" and "blockers" in unstructured Slack and call data? How often does Akkari surface something that was not actually a commitment?

3. You position this as "built for AI-native startups" — how do you define that customer profile, and what is the specific customer size (headcount, ARR, number of accounts managed) where Akkari delivers the most value?

4. The execution capability — drafting emails, creating Linear tickets, provisioning access — requires system permissions and integrations. How do you handle customer data security and the compliance requirements around AI reading external Slack communications?

5. OrderAhead scaled through marketplace network effects; BLADE scaled through trading volume. How does the customer operations problem you are solving scale — is this purely a seats business, or is there a network or data flywheel that makes each successive customer more valuable?

6. How do you measure the business outcome that Akkari delivers — churn reduction, NPS improvement, expansion revenue increase — and do you have early data from customers showing measurable improvement in any of these metrics?

7. The "AI execution system" framing implies a much larger vision than customer operations. What is the two-year expansion plan beyond customer success, and how do you avoid being too broad too early?

8. You require request access rather than self-serve onboarding. What is your onboarding process, what does the go-live timeline look like for a new customer, and what is the primary implementation complexity?

9. Gainsight and ChurnZero are established in enterprise customer success. Are you competing in the same accounts they serve, or targeting a segment (AI-native startups) that those tools have not historically served well?

10. Your founding team has CRO and COO experience in addition to engineering. How is that operational expertise shaping product decisions — are you building for the workflow you would have wanted at OrderAhead?
"""

analyses["aktoria-robotics"] = """# Aktoria Robotics — VC Analyst Investment Memo

**YC Batch:** S26 | **Location:** San Francisco, CA | **Category:** Robotics / Enterprise Software / Teleoperation
**Team:** 2 (Shreenabh Agrawal & Jaskaran Singh Walia, Co-founders) | **Founded:** 2026 | **Website:** https://aktoria.com
**Data Confidence:** Low — Website is minimal (three product categories with no detailed descriptions); analysis relies primarily on YC profile data, YC launch post title, and founder backgrounds.

---

## Industry Reality and Underlying Pain

The most significant bottleneck in the commercial robotics industry is not hardware capability — modern robots can perform a remarkable range of physical tasks — but deployment reliability. A robot placed in a novel environment, presented with an edge case it was not trained on, or encountering unexpected obstacles will fail in ways that range from minor inefficiency (stopping and waiting for human intervention) to catastrophic (damaging product, equipment, or people). The current state of autonomy for commercial robots, despite years of investment, still requires human intervention far more frequently than industrial operators would tolerate for continuous operations.

Teleoperation — having a human remotely control a robot in real time — is the established solution for situations requiring human-level judgment that autonomous systems cannot yet provide. But traditional teleoperation is expensive, requires specialized operators who are physically present or connected with low-latency links, and does not scale easily across multiple robots or geographies. A warehouse operator with 50 robots faces a dilemma when one robot encounters an edge case: dispatch a floor worker to manually intervene (expensive, slow, pulls labor from other tasks), wait for the robot to resolve it autonomously (often impossible), or maintain a standing team of teleoperation specialists (prohibitively expensive).

The "Human as API for robots" positioning reflects a specific architectural insight: rather than treating teleoperation as an emergency intervention requiring specialized staff, Aktoria is building teleoperation as an on-demand service layer — standardized interfaces that allow any qualified operator anywhere in the world to step in and control any robot in the Aktoria network when autonomous systems encounter their limits.

## Why This Problem Deserves a Company Now

Several conditions have converged to make this moment right. The physical robotics hardware market has scaled significantly: humanoid robots from Figure, Apptronik, and 1X; warehouse robots from Boston Dynamics, Locus Robotics, and Berkshire Grey; agricultural robots from Carbon Robotics and FarmWise — all represent deployed or near-deployed systems that will encounter edge cases requiring human intervention. The sheer number of robots being deployed commercially creates the volume necessary for a teleoperation-as-a-service business to build a viable operator network.

The geographic arbitrage opportunity has also emerged: high-bandwidth internet connectivity in emerging markets (India, Philippines, Eastern Europe) creates the possibility of skilled robot operators working remotely at a fraction of the cost of operators in the markets where robots are deployed. The YC launch post title — "Aktoria Robotics is the teleoperation layer to speed up robot deployments" — emphasizes speed of deployment as the customer value, suggesting that early robot deployments are delayed or abandoned because customers cannot solve the edge-case intervention problem at acceptable cost.

The CMU robotics graduate and Microsoft/MIT/Cambridge/NUS researcher background of the two founders provides the technical credibility to build robust teleoperation software, while the India/IISc Bangalore connection suggests potential early operator network development in South Asia.

## What Customers Did Before

Before solutions like Aktoria, robot deployers solved the intervention problem through several imperfect approaches. Some maintained in-house teleoperation teams with dedicated staff who monitored robot feeds and intervened when needed — expensive and difficult to scale across shifts and geographies. Others accepted higher rates of robot failure and stoppage as a cost of autonomous-only deployment, building in buffer capacity and accepting lower throughput. Established teleoperation software companies like Formant, Freedom Robotics (acquired by Symbotic), and Tangram Vision provided robot monitoring and control infrastructure, but these are platforms requiring significant integration work rather than on-demand operator services.

## Product Mechanics

The Aktoria website organizes its offering into three categories: Teleop Software, Operators, and Training Data. This three-part structure is revealing. The Teleop Software provides the technical interface layer — standardized teleoperation controls that work across different robot platforms, allowing a single operator to control robots from different manufacturers without retraining. The Operators component appears to be a staffed teleoperation service — a network of trained human operators who can be dispatched on demand to control any robot in the Aktoria ecosystem. The Training Data component suggests that teleoperation sessions generate high-quality human demonstration data that can be used to train autonomous robot policies — creating a data flywheel where each human intervention makes future autonomous performance better.

This three-layer model is architecturally sophisticated. The software provides the platform, the operators provide the immediate value (solving the edge case problem today), and the training data provides the long-term moat (teaching robots to handle edge cases autonomously using data from human demonstrations). If this model works, Aktoria's teleoperation business would naturally decrease as each robot system becomes more capable, but the training data business would grow as the data library expands — a potentially sustainable business model that does not depend on autonomous failure rates remaining high forever.

## Key Wedge and Differentiation

The key wedge is the combination of standardized cross-platform teleoperation software with an on-demand operator network. Most teleoperation software is platform-specific (designed for one robot manufacturer) and requires customers to staff their own operators. Aktoria's platform-agnostic approach and staffed operator network create a much lower barrier to deployment: a robot company can plug into Aktoria and immediately have access to both the software and the human operators necessary to maintain service quality during the autonomous capability gap.

The training data angle is a potentially powerful flywheel: Aktoria's operator network generates proprietary demonstration data across diverse robot platforms and edge case scenarios. If this data is sufficiently high-quality and diverse, it becomes a defensible asset that robot manufacturers and autonomy developers would pay for, creating a second revenue stream orthogonal to the teleoperation service.

The India Prime Minister Awardee recognition for co-founder Shreenabh Agrawal and the extensive academic research background of co-founder Jaskaran Singh Walia (Microsoft, MIT, CMU, Cambridge, NUS) suggest a team with both the technical depth to build the software layer and the potential network for early operator recruitment from academic and engineering communities in India.

## Customer Profile

The primary customers for Aktoria's teleoperation service are robot manufacturers and robot deployers. Robot manufacturers (companies like Figure, Apptronik, 1X, Boston Dynamics) need teleoperation capability as a component of their robot systems — either to provide to their customers directly or to use in-house for training data generation. Robot deployers (warehouses, manufacturing facilities, agricultural operators) need on-demand intervention capability to maintain operational SLAs. The buyer in both cases is an engineering or operations leader responsible for robot deployment success, not a software buyer making a SaaS purchasing decision. This is an enterprise and B2B technical sale with long cycles and high switching costs once integrated into a robot deployment.

## Business Model and Pricing

No pricing is publicly disclosed. The business model likely has multiple components (inference): a software licensing fee for the Teleop Software platform, a time-based fee for operator services (pay-per-hour or subscription for committed operator availability), and potentially a data licensing fee for training data generated by operator sessions. Given the enterprise nature of the customer and the operational criticality of the service, pricing is likely negotiated rather than listed publicly. Annual contract values for an enterprise robot deployment could range from $50,000 to $500,000+ depending on the number of robots, frequency of intervention, and geographic complexity (inferred).

## Competitive Landscape

The teleoperation and robot monitoring space includes several established players. Formant provides robot operations software with teleoperation capabilities and remote monitoring, serving multiple robot platforms. Reach Robotics and Phantom Auto have worked in teleoperation for autonomous vehicles. Sanctuary AI and 1X Technologies operate their own teleoperation networks to support their proprietary humanoid robots but are not platform-agnostic. The specific gap Aktoria targets — a platform-agnostic teleoperation service with a staffed operator network and training data generation — does not have a clear direct competitor that offers all three components. The risk is that robot manufacturers (Figure, Boston Dynamics, Apptronik) build their own teleoperation infrastructure rather than using a third-party service.

## Expansion Path

The expansion path follows the robot industry's development trajectory. As more robots are deployed commercially, the volume of edge cases requiring intervention grows, creating demand for more operators and a more diverse software platform. The training data business grows with each additional operator session, creating a proprietary dataset that becomes more valuable as autonomous driving and manipulation capabilities develop. Geographic expansion of the operator network from initial markets to lower-cost labor markets increases margin while maintaining service quality. A potential hardware integration — purpose-built teleoperation workstations for operators — could create an additional product revenue stream.

## What Is Missing from Public Data

The company is in the Summer 2026 batch and is extremely early stage. No customers, revenue, or deployment metrics are available. The specific technical approach to cross-platform robot compatibility — how Aktoria's software interfaces with robots from different manufacturers, each with proprietary control systems — is not detailed. Whether operator sessions are truly real-time teleoperation or some form of shared autonomy (human provides high-level guidance, robot handles low-level execution) is not clear. The operator training program and quality control for the operator network are not described. The data licensing business model and whether robot manufacturers would be willing to use third-party training data from operator sessions are significant open questions.

## Founder Interview Questions

1. Which robot platforms does Aktoria currently support, and how did you solve the cross-platform compatibility challenge given that each robot manufacturer has proprietary control interfaces?

2. The "Operators" category implies a staffed network of human operators. How many trained operators are in the network currently, how were they recruited and trained, and what geographies are they based in?

3. The training data business model is potentially the most valuable long-term component. Have you had conversations with robot manufacturers about purchasing operator-generated demonstration data, and what is their receptivity?

4. What is the latency of the teleoperation connection, and how do you handle the safety risks of delayed control response when operating in physical environments with humans present?

5. Robot manufacturers like Figure and 1X have their own internal teleoperation teams for training data generation. Why would they use Aktoria rather than building their own operator network?

6. What are the first two or three customers in your pipeline, and what is the specific robot deployment scenario they need Aktoria for?

7. The YC launch mentions "speeding up robot deployments" — does this mean Aktoria is used during the deployment ramp-up phase until autonomy improves, or as an ongoing service for perpetual edge case coverage?

8. How do you handle the liability and insurance questions when a human operator (potentially in India) remotely controls a robot that then causes physical damage in a US warehouse?

9. What is your operator quality control process — how do you ensure operators maintain service quality, and what is the consequence of a poor operator intervention?

10. The training data flywheel logic implies Aktoria's teleoperation business would eventually make itself unnecessary as robots become more autonomous. How do you think about the long-term business model evolution as autonomy capabilities improve?
"""

for slug, content in analyses.items():
    path = os.path.join(BASE, slug, "analysis.md")
    with open(path, 'w', encoding='utf-8') as f:
        f.write(content)
    print(f"Wrote {slug}")

print("All done with batch 2")
