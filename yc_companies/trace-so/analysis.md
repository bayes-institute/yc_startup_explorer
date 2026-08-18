# Trace — Investment Memo

**Batch:** YC S25
**Stage:** Seed
**Location:** London, United Kingdom
**Team Size:** 3
**Tagline:** Context-aware orchestration between humans and AI
**Funding:** $3M raised (TechCrunch, February 2026)

---

## 1. Industry Reality and Underlying Pain

Enterprise teams are drowning in AI tools and starving for AI outcomes. The adoption pattern of AI in organizations over 2023-2025 has been consistent: individual productivity tools adopted enthusiastically by employees (ChatGPT, Copilot), followed by stalled attempts to build departmental or cross-functional automation that actually changes how work flows. The gap between what AI can theoretically automate and what organizations have actually automated in production is enormous.

The blockage is not AI capability. Frontier models can now handle a wide range of business tasks — information extraction, classification, summarization, drafting, routing decisions, data transformation. The blockage is orchestration and context. Business processes do not fit neatly into the input-output pattern of a single AI call. They span multiple systems (CRM, ERP, email, Slack, databases), involve multiple decision points (some safe to automate, some requiring human judgment), and require context that accumulates over time and across departments.

No-code automation tools (Zapier, Make) were built for deterministic rule-based workflows and bolt on AI as an add-on. They cannot handle branching, ambiguous routing, or tasks that require judgment. Traditional enterprise workflow platforms (ServiceNow, Pega, Appian) are powerful but require significant engineering resources to implement and maintain. Custom engineering (building on LangChain, LlamaIndex, or custom LLM wrappers) takes months, requires dedicated AI engineering resources, and produces point solutions that do not generalize.

The result: operations teams that understand what they want to automate cannot build it without engineering, and engineering teams that could build it do not have the time. This gap keeps most AI automation stuck in pilots.

---

## 2. Why This Problem Deserves a Company Now

The moment is right because the category is now proven at the individual tool level but not yet at the workflow level.

Microsoft Copilot, GitHub Copilot, and department-specific AI tools have created organizational familiarity with AI assistance. The question has shifted from should we use AI to how do we make it work across our operations. This shifts the buyer conversation from technology skepticism to implementation support — a much easier sales environment.

Simultaneously, the failure mode of AI pilots has become visible. Organizations that ran AI proofs-of-concept in 2023-2024 often found the demos impressive and the production deployment unsuccessful because the tooling for integrating AI agents into live operational workflows — with human oversight, error handling, and cross-system context — did not exist. Trace is building that tooling.

The specific innovation enabling Trace’s approach is the convergence of reliable LLM tool calling (structured function invocation), improved long-context models that can maintain state across a conversation, and lightweight integration infrastructure (webhooks, API connectors) that makes connecting SaaS applications faster than ever before.

Trace’s $3M seed (TechCrunch, February 2026) validates that investors see the category as real and the team as credible.

---

## 3. What Customers Did Before

Before platforms like Trace, enterprise teams had four unsatisfying options:

**Do nothing**: Continue the manual workflow as-is. Routing decisions made by humans checking email or Slack, tasks tracked in spreadsheets, context maintained in people’s heads. Expensive, slow, and error-prone, but requires no new tooling.

**Zapier / Make / n8n**: Rule-based automation for deterministic workflows. Works for simple integrations (when X happens, do Y) but fails when workflows require judgment, branching on content, or handling of ambiguous or novel cases. Bolting AI onto Zapier works for simple prompts but not for complex multi-step processes.

**Custom engineering**: Build AI workflow systems from scratch using LangChain, internal orchestration code, or cloud-native serverless functions. This produces purpose-built solutions but requires ML engineering resources, takes months per workflow, and creates a backlog of automation requests that operations teams cannot clear without growing the engineering team.

**Enterprise BPM platforms (ServiceNow, Pega, Appian)**: Full enterprise workflow management with AI add-ons. Powerful but require specialized implementation resources (typically consulting partners), cost $200K-$1M+ per year for enterprise licenses, and are geared toward IT-managed processes rather than business-team-managed operational workflows.

Trace’s target is the large middle: teams that are beyond the simplicity of Zapier but cannot access enterprise BPM investment levels, and that want non-technical operations staff to build and manage workflows without engineering involvement.

---

## 4. Product Mechanics

Trace is a visual workflow orchestration platform with the following core mechanics:

**Context-aware orchestration**: Agents running on Trace have shared context across systems and across process steps. Unlike stateless API call chains, Trace maintains a model of what has happened across the workflow — decisions made, information gathered, human inputs received — and makes that context available at each step.

**Automatic human-AI routing**: The platform automatically identifies which tasks within a workflow can be AI-automated and which require human input. This is the key intelligence layer: not every step should be automated, and knowing which steps need human judgment — and routing them appropriately — is the difference between a workflow that works and one that fails.

**Visual process builder**: Non-technical teams can build visual workflows that combine AI agents and human steps without writing code. This is the no-code/low-code interface that unlocks adoption by operations teams.

**Integration with existing tools**: Trace embeds in existing tools and communication channels rather than requiring teams to learn a new interface. The implication is native integrations with Slack, email, CRMs, and other common business systems.

**Process improvement over time**: By modeling how tasks flow between departments, the system builds a persistent understanding of operations — improving how agents and teams collaborate over time. This suggests a learning loop where routing and context models improve with usage.

**Deployment validation**: Every deployment is automatically checked for critical quality issues before it goes live — suggesting automated testing or validation against defined quality criteria before a workflow is activated in production.

---

## 5. Key Wedge and Differentiation

Trace’s key wedge is the human-AI routing intelligence layer combined with non-technical buildability. This is distinct from both no-code tools (which lack intelligent routing) and AI agent frameworks (which require engineering to deploy).

The insight that not every task should be automated, and building the intelligence to make that determination automatically, is a more mature take on enterprise AI deployment than most competitors. Most automation tools assume the workflow designer knows upfront which tasks go to AI and which to humans. In practice, that boundary shifts as AI capabilities improve, as edge cases surface, and as the organization’s confidence in AI grows. A platform that dynamically routes based on task characteristics and confidence thresholds is more resilient than one with fixed routing rules.

The shared context across systems framing addresses the most common reason enterprise AI agents fail: they cannot see what has already happened in a process because each step is stateless. If Trace genuinely maintains cross-system, cross-step context in a way that makes agents more accurate and reduces repetitive information gathering, this is a meaningful technical differentiation.

Tim Cherkasov’s PM background at Copper (institutional digital asset custody, delivered a product for State Street) and Artur Romanov’s engineering background at Deliveroo (built the grocery data enrichment ML pipeline across millions of items) give the team credibility in building enterprise-grade production systems.

---

## 6. Customer Profile

Primary buyer: Operations leaders and heads of department at mid-market to enterprise companies (50-5000 employees) who are trying to automate cross-functional workflows without growing their engineering team. Titles: VP of Operations, Head of Revenue Operations, Chief of Staff, Director of Customer Operations.

Daily users: Operations managers, business analysts, and team leads who build and maintain workflows. These are non-technical users who understand the business process deeply but have been blocked from automation because they cannot code.

Target verticals (inferring from team background and S25 timing): Financial services operations (KYC/AML workflows, reporting), logistics and supply chain (Deliveroo-adjacent, order routing), customer service operations (ticket triage and routing), HR operations (hiring process orchestration), and SaaS company operations (customer success workflows, renewal orchestration).

The TechCrunch coverage and $3M raise suggests Trace has at least some paying customers and enough early proof of concept to attract institutional interest. UK/London base gives natural access to European financial services and tech companies as early adopters.

---

## 7. Business Model and Pricing

No pricing is published. The natural pricing model for this category is:

**SaaS by seat or by workflow**: Annual subscription per seat (operations team members who build and use workflows) or per number of active workflows, with pricing tiers based on usage volume (number of workflow runs per month, number of integrations).

**Usage-based component**: Inference costs and integration calls scale with workflow volume, suggesting a usage-based pricing layer on top of a base subscription.

Comparable pricing in the workflow automation market:
- Zapier Business: $49-$99/user/month
- Make: $9-$29/workflow/month based on operations
- Workato (enterprise): $10K-$100K/year depending on scope
- ServiceNow: $100K-$1M+/year enterprise

Trace, positioned above Zapier but below enterprise BPM, likely targets $25K-$150K/year per enterprise customer at maturity. Early pricing is likely land-and-expand: start with a department-level pilot at modest cost, expand as teams demonstrate ROI.

---

## 8. Competitive Landscape

**No-code automation:**
- Zapier, Make, n8n: Large installed base, simpler workflows, limited AI intelligence. The defining constraint is deterministic rule-based logic — they cannot handle the routing intelligence Trace describes.

**AI agent frameworks:**
- LangChain, LlamaIndex, CrewAI: Developer-facing frameworks that require engineering. Not competitive for non-technical teams.

**Enterprise AI workflow platforms:**
- Relevance AI, Lindy, Bardeen: AI workflow automation for business teams. Direct competitors in the same category.
- Zapier AI (new): Zapier is adding AI-native workflow features, leveraging its massive existing user base. This is the most significant competitive threat — incumbent with distribution adding Trace’s differentiated capability.
- Make Scenarios AI: Similar pattern of established players adding AI.

**Enterprise BPM with AI:**
- ServiceNow AI, Pega Infinity: Well-funded incumbents adding AI to enterprise workflow. Too expensive and complex for mid-market, but competition in the enterprise segment.

**Key competitive dynamics**: The no-code AI workflow category is crowded and converging. The companies that will win are those that achieve enterprise-grade reliability and security at a price point operations teams can approve without IT procurement, or those that achieve viral adoption within a specific vertical. Trace’s human-AI routing intelligence and context sharing are differentiators, but they must be durable advantages as competitors will add similar features.

---

## 9. Expansion Path

Near term: Establish paying enterprise customers in the UK market across 2-3 target verticals. Use the London fintech ecosystem (abundant operations teams at scale-up financial services companies) as the launch market where Tim’s Copper background gives warm introductions.

Medium term: Expand to the US market — a significantly larger TAM — with a focused vertical playbook. US financial services, US logistics tech, and US SaaS operations are natural targets given team background. Hire US-based sales to run the expansion.

Longer term: As the platform learns operational patterns across many customers, develop vertical-specific pre-built workflow templates and domain-specific routing intelligence — compressing time-to-value for new customers in proven verticals. This transforms the platform from a build-your-own tool to a template-and-customize approach that accelerates adoption.

Data monetization: If Trace builds sufficient workflow data across customers (anonymized, aggregated), it could offer operational benchmarking — here is how similar companies handle this workflow — as a premium product.

Potential acquisition interest: Trace’s human-AI routing intelligence and context layer would be valuable to any enterprise software company (Salesforce, ServiceNow, HubSpot) trying to add genuine workflow intelligence to their existing platforms.

---

## 10. What Is Missing from Public Data

- No customer count or names despite being a funded YC S25 company with TechCrunch coverage
- No revenue or ARR (the $3M raise was seed funding, not an indicator of revenue)
- The website is high-level and product-thin — no screenshots, no product demo, no pricing, no clear description of specific integrations available today
- No detail on the technical architecture: what models power the routing intelligence, how context is stored and maintained, how the platform handles multi-tenant security
- No case studies, testimonials, or quantified outcomes from early customers
- The specific verticals or use cases where Trace has deployments are unknown
- Whether Trace competes with or complements existing tools like Zapier is not clearly articulated
- No description of the current integration library — which specific tools (Salesforce, HubSpot, Slack, Jira, etc.) are natively connected
- No detail on how the automatic human-AI routing decision is made technically — rules-based, model-based, or hybrid

---

## 11. Founder Interview Questions

1. You have raised $3M and are 1+ year into YC S25. How many paying enterprise customers do you have, what is your ARR, and what does the average contract look like in terms of size and use case?

2. The core claim is that Trace automatically identifies which tasks can be AI-automated and which need human input. How does this routing work technically — is it a classification model, confidence thresholds on AI outputs, rules defined by the workflow builder, or some combination — and what is the false negative rate?

3. What does the shared context across systems look like in practice? How is context stored, how long does it persist, and what happens when context from a previous step conflicts with new information from a later step?

4. Your homepage describes 6 departments connected and 4,291 workflow runs. Are those from paying customers, internal use, or pilots? What types of workflows are generating the most run volume?

5. Zapier is your most obvious competitive analog and has announced AI-native workflow features. What do you have today that a Zapier team could not replicate in 6-12 months, and how are you managing the risk of being outrun by a competitor with Zapier’s distribution?

6. You are positioned for non-technical users to build and run workflows without engineering. In practice, how much implementation support does a new customer need before their first workflow goes live — hours, days, weeks? What is the biggest barrier to self-service adoption?

7. Enterprise workflow tools face a reliability bar that consumer AI tools do not — a workflow that fails 1% of the time or routes incorrectly 5% of the time causes real operational harm. How do you measure and guarantee reliability for production workflows?

8. Tim’s background is fintech/institutional products (Copper, State Street) and Artur’s is logistics ML (Deliveroo). What vertical are you most deeply embedded in today, and does the product have vertical-specific intelligence or is it fully horizontal?

9. You raised a $3M seed from whom, and what is the expected runway? Given the capital, what are the two or three milestones that unlock the Series A, and what is the timeline?

10. Workflow orchestration data — what tasks get routed to AI, what context matters for each workflow type, how human review decisions improve routing — compounds over time into a significant advantage. Are you building a feedback loop where customer workflow data improves the routing model, and if so, how are you handling the privacy and consent aspects of that data use?
