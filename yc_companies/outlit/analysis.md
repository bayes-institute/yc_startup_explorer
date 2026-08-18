# Investment Memo: Outlit

**YC Batch:** W25
**Stage:** Early (2-person team)
**Location:** San Francisco, CA
**Tagline:** Customer Context for Agents
**Website:** https://outlit.ai/

---

## 1. Industry Reality and Underlying Pain

B2B SaaS companies have accumulated customer data across a sprawling archipelago of tools: CRMs hold deal history and account ownership, billing systems hold subscription and payment state, product analytics tools hold usage telemetry, support platforms hold ticket history, and communication tools hold relationship context. None of these systems were built to talk to each other in a semantically coherent way. The result is that customer identity is perpetually fragmented: the same company may appear as twelve different records across six systems, with mismatched email domains, different name spellings, separate workspace IDs, and conflicting ownership fields.

Human customer success managers have learned to live with this by performing manual reconciliation before every important touchpoint. Before a QBR, a CSM might spend two hours pulling data from five tabs. Before a renewal conversation, a RevOps analyst runs a spreadsheet join. This is expensive, error-prone, and does not scale. Humans can at least recognize that similarly named companies are the same customer; AI agents cannot.

As enterprises push AI into customer-facing workflows -- automated renewal outreach, churn-risk escalation, onboarding monitoring, expansion signal detection -- the fragmented identity problem becomes a hard technical blocker. An agent that calls a CRM API and a billing API will get two different representations of the same customer and have no principled way to know they are the same entity, which source wins in a conflict, or what changed. The result is that AI agents either produce confidently wrong outputs, or require so much defensive prompt engineering that they become slow and expensive. The model is not the bottleneck; the context layer is.

---

## 2. Why This Problem Deserves a Company Now

Three forces have converged to make this the right moment.

**Agentic AI is moving from demos to production workflows.** Enterprises are no longer piloting chatbots -- they are deploying agents that take real actions: update CRM records, send customer emails, open escalations, prepare QBR decks. These agents require resolved, evidenced customer state before they act, not a pile of API responses.

**The MCP protocol is standardizing tool access but leaving identity resolution unsolved.** MCP servers give agents a way to call tools, but calling a Stripe MCP and a HubSpot MCP does not tell the agent whether the customer in Stripe is the same as the company in HubSpot. Access is not assembly. The context layer that bridges tool access and usable customer state is the missing piece.

**Customer success teams are under pressure to do more with less.** SaaS companies face pressure on net revenue retention in a tighter market. CSM headcount is frozen or shrinking while account lists grow. The only way to cover every account is to delegate monitoring and preparation to AI -- which only works if AI has reliable customer context.

Outlit is building the layer between fragmented raw data and agent-ready customer state, a category they call customer context infrastructure. This is a timing play: too early two years ago when agentic workflows were not in production, and potentially too late in two years when larger platforms will attempt to own this space.

---

## 3. What Customers Did Before

Before Outlit, customer-facing teams handle fragmented customer data in several ways.

**Manual reconciliation by CSMs:** Pull data from four to six systems into a spreadsheet before each customer meeting or renewal. This consumes 30 to 50 percent of a CSM's time on non-relationship work.

**RevOps-built pipelines:** Engineering or RevOps teams write custom scripts that join Salesforce, Stripe, and Mixpanel on a shared identifier such as email domain or company name. These break every time a schema changes, a new field is added, or a new tool is adopted.

**CDP implementations:** Segment or Rudderstack collect events and customer identifiers, but CDPs are built for marketing activation downstream pipelines, not real-time agent-time reasoning with evidence and action boundaries.

**CRM as sole source of truth:** Treating the CRM as the authoritative record, ignoring that billing, product, and support data frequently contradict it.

**Ignoring the problem:** Many AI agent deployments pass raw API responses to the LLM and hope the model figures out reconciliation in the prompt. This works for simple cases and fails expensively in production.

---

## 4. Product Mechanics

Outlit operates in three layers.

**Ingestion and Identity Resolution:** Connects to tools a B2B SaaS company already uses -- Stripe, PostHog, Pylon, HubSpot, Slack, Gmail, Granola, and others. It resolves customer identity across mismatched records using probabilistic and rule-based matching on email domain, company name normalization, workspace IDs, and billing identifiers. The result is a unified customer graph where each real-world customer maps to exactly one logical entity regardless of how many system records represent them.

**Fact and Signal Extraction:** Takes unstructured interactions -- support tickets, Slack threads, email threads, call transcripts -- and extracts structured facts and signals: churn risk indicators, onboarding friction points, expansion signals, relationship health markers. Each fact carries an evidence chain pointing back to the source record and timestamp.

**Agent-Facing Interfaces:** Exposes the resolved customer context through CLI, MCP server, and REST API. An AI agent building a renewal playbook calls Outlit's MCP to get a structured customer profile -- billing status, usage trends, open support issues, recent conversation signals, action boundaries -- rather than calling five upstream APIs and reconciling the results itself. Outlit also includes an agent builder for teams that want Outlit to run the monitoring and action workflow directly, with configurable instructions, controls, and approval gates.

The enterprise tier adds SSO/SAML, audit logs, permissions and approvals, and source-level provenance tracing. SOC 2 Type II and ISO 27001 certifications are claimed. Outlit advertises a 30-minute time-to-value, suggesting a connector-first, no-configuration approach rather than requiring field mapping or workflow building.

---

## 5. Key Wedge and Differentiation

The core wedge is identity resolution as a service for AI agents. CDPs are built for marketing pipelines and event streaming, not agent-time reasoning. CRMs store human-entered account records but do not automatically incorporate billing, product usage, or unstructured conversation context. Data warehouses centralize storage but do not resolve which account an agent should act on or provide real-time queryable interfaces with evidence. Generic AI agent platforms handle orchestration but assume context is already available upstream.

Outlit's differentiation combines: automated identity resolution across heterogeneous SaaS tools, evidence-attached structured facts derived from unstructured interactions, agent-native interfaces through MCP and API, and action boundaries that prevent agents from acting on unresolved or evidentially weak data. The action boundary concept -- where the context layer tells the agent what it is and is not allowed to do given the current state of evidence -- addresses a real safety concern in agentic deployments and is particularly novel.

The 30-minute go-live claim, if substantiated, is a meaningful moat: it suggests pre-built connectors and automatic configuration that would be difficult for an enterprise data team to replicate without months of integration work.

---

## 6. Customer Profile

**Primary buyer:** Head of Customer Success, VP of Revenue Operations, or Chief Revenue Officer at a B2B SaaS company with 50 to 5,000 employees. Economic pain is most acute where annual contract values are high enough to justify CS attention, customer data spans three or more systems, and the company is already experimenting with AI agents in GTM workflows.

**Secondary buyer:** Enterprise IT or Security, for the compliance and governance features including SSO, audit logs, and SOC 2.

**Early adopter profile:** Series B through D B2B SaaS companies with dedicated CS teams but without engineering resources to build custom data pipelines. Companies that have already deployed an AI assistant but found it failed because it did not know the customer.

**Expansion within account:** Start with one workflow such as renewal monitoring. Expand to onboarding, expansion, and support as the customer graph proves reliable. The platform becomes stickier as more connectors are active and more workflows depend on the resolved identity layer.

---

## 7. Business Model and Pricing

Public pricing is not available. The likely model is a SaaS subscription based on one or more of: number of customer accounts monitored, number of connected data sources, number of active agent workflows, or seat count. Enterprise tier adds compliance and governance features at a premium.

API and MCP consumption pricing is plausible for teams that use Outlit as infrastructure rather than a managed agent, analogous to data API pricing models charged per query or per customer profile resolved.

The 30-minute setup claim suggests a self-serve or low-touch sales motion at the SMB end, while the enterprise page with "talk to founders" and "request security brief" CTAs indicates high-touch enterprise sales at the upper end. At two people (founders only), the company is almost certainly pre-revenue or in very early revenue stages with design partners.

---

## 8. Competitive Landscape

**Direct competitors:** Vitally, Gainsight, ChurnZero, and Planhat are CS platforms that aggregate customer health data, built for human CSMs rather than AI agents. They produce dashboards, not agent-queryable context objects. People.ai is a revenue intelligence layer focused on sales rather than customer success.

**Adjacent threats:** Salesforce Data Cloud and Einstein represent the most dangerous incumbent threat for companies already in the Salesforce ecosystem. HubSpot is moving toward unified customer views within their platform but siloed to HubSpot data. Segment (Twilio), if it adds agent-native interfaces and identity resolution, competes directly.

**Developer-layer threats:** LangChain and LlamaIndex provide agent memory and context management but are developer tools, not out-of-the-box business solutions with pre-built connectors and enterprise compliance.

**The primary competitive risk:** A larger platform bundles customer context resolution into their core offering and makes a standalone layer unnecessary for the majority of the market. This risk is highest from Salesforce, which already has the CRM relationship and is building the Data Cloud layer.

---

## 9. Expansion Path

**Near-term (0 to 18 months):** Deepen connector library, improve identity resolution accuracy, build out the agent builder so Outlit can own the workflow execution layer in addition to the context layer. Establish first paying enterprise contracts.

**Medium-term (18 to 36 months):** Expand from CS into adjacent GTM functions -- sales intelligence for reps preparing for calls, support for tickets with full customer context attached, revenue operations for forecast accuracy. Each new function uses the same underlying customer graph, increasing data network effects within an account.

**Long-term:** Become the authoritative customer data layer for an enterprise's entire AI stack. Every agent that touches a customer queries Outlit rather than hitting upstream APIs directly. At this scale, it is a platform business with high switching costs: the resolved identity graph is the moat, not the connectors.

**Geographic expansion:** The problem is not US-specific. English-language markets in the UK, Australia, and Canada are natural first expansions. Any B2B SaaS company globally faces the same data fragmentation problem.

---

## 10. What Is Missing from Public Data

- Revenue and traction: No ARR, customer count, or growth rate is publicly disclosed. Zero news coverage and zero job postings are consistent with a company still in design-partner mode.
- Connector depth: The website lists integrations but does not specify how many connectors exist, how deeply they integrate, or the maintenance burden as upstream APIs change.
- Identity resolution accuracy: The quality of the product hinges on resolution accuracy. No accuracy benchmarks or error rate data is public.
- Pricing: No public pricing. Business model and ACV are unknown.
- Founder backgrounds: Josh Earle and Leo Paz have minimal publicly available background information. Their prior experience in customer data, AI engineering, or enterprise sales is not visible from public sources.
- Agent builder maturity: Whether the dual positioning as both a context layer and an agent builder is a coherent strategy or premature expansion is unclear.
- Action boundary enforcement: Implementation details of how permissions are defined, enforced, and audited in practice are not public.

---

## 11. Founder Interview Questions

1. Walk me through the identity resolution algorithm in detail -- when two records from different systems might be the same customer, what signals do you use to make that judgment, and what happens when you are wrong?

2. What does your earliest design partner look like -- company size, tool stack, which workflow did you start with, and what measurable outcome have they seen from using Outlit?

3. You position Outlit as infrastructure for other agents via MCP and API and also as a managed agent itself -- which do you see as the primary go-to-market and how do you avoid channel conflict or product confusion between the two?

4. How does Outlit handle schema changes in upstream tools -- when Stripe or HubSpot updates their API or data model, what is the maintenance burden and who absorbs it?

5. Gainsight, Vitally, and ChurnZero are all building AI features into their CS platforms. Why will an enterprise choose a standalone customer context layer over an AI upgrade from their existing CS tool?

6. What does your 30-minute setup claim actually cover -- which connectors, how much data, and what is the experience for a customer whose data is dirtier or more complex than your prototype case?

7. What is the pricing model and what is your target ACV at which the unit economics of your current two-person team become viable?

8. Garry Tan is your group partner -- what specific advice or introductions has the YC relationship produced, and how are you leveraging the YC network for enterprise sales?

9. What is the evidence quality bar you require before an agent is allowed to act? How do you prevent an agent from taking a damaging action based on a false positive signal?

10. Where do you see the business in three years -- are you the infrastructure layer that every CS AI agent plugs into, or are you the CS AI agent itself, and how do you decide which direction to push?
