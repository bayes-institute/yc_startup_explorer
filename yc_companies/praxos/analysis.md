# Praxos -- Investment Memo

**Batch:** S24 | **Stage:** Seed | **Team:** 3 | **Location:** Miami, FL
**Tagline:** Messaging workspace for people and AI agents

---

## 1. Industry Reality and Underlying Pain

The rise of agentic AI has created a fundamental infrastructure problem: AI agents need a place to live in the communication layer. Today's agent frameworks produce outputs that land in log files, developer consoles, or purpose-built dashboards that non-technical stakeholders never look at. The feedback loop between humans and agents is broken because agents operate in places humans do not naturally spend their time.

Simultaneously, businesses and individuals have fragmented their communication across SMS, iMessage, WhatsApp, Telegram, and Slack. Each channel has different user bases, different notification expectations, and different norms around response time. AI tools that require users to visit a separate app or interface are asking people to change their communication habits -- a notoriously high-friction ask.

The underlying pain is coordination friction at the human-AI boundary: getting an agent to do something requires leaving a conversational interface, visiting a dashboard, configuring a task, and returning to the messaging thread to share the result. For individuals and small teams, this is annoying enough to avoid. For businesses deploying agents to serve customers or automate workflows, it is a structural barrier to adoption.

---

## 2. Why This Problem Deserves a Company Now

Three structural shifts create the current window:

- **Agent capability crossed the threshold.** LLMs in 2024-2025 are capable enough to reliably complete multi-step tasks -- booking meetings, drafting content, summarizing threads, querying databases -- when given clear, conversational instructions. The interface bottleneck, not the capability bottleneck, is now the limiting factor.
- **Messaging platforms opened APIs.** WhatsApp Business API, Telegram Bot API, Slack agent and workflow APIs, and iMessage Business Chat provide programmable surfaces that a product like Praxos can build on top of. This infrastructure to embed agents into messaging did not exist at scale five years ago.
- **The agent deployment gap is widening.** Enterprise AI spending is accelerating, but most of the value is trapped in developer tools and internal dashboards. Businesses that want customers or employees to interact with AI agents through existing messaging channels have no off-the-shelf solution.

The company that owns the messaging layer for human-agent collaboration can become the default coordination substrate for AI-enabled businesses -- a position analogous to what Twilio built for programmatic SMS or what Intercom built for customer support messaging.

---

## 3. What Customers Did Before

Prior to products like Praxos, deploying AI agents in a messaging context required:

1. **Custom bot development:** Building WhatsApp bots or Slack integrations from scratch using platform APIs. Requires engineering resources, ongoing maintenance, and separate orchestration logic for each channel.
2. **Zapier or Make workflows:** Automations that could trigger actions from messages but lacked conversational context, memory, and the ability to handle dynamic back-and-forth exchanges.
3. **Purpose-built SaaS tools:** Drift, Intercom, and ManyChat for structured chatbots -- but these are scripted decision trees, not agentic systems that can reason and adapt.
4. **Internal dashboards:** For employees interacting with AI agents, the typical workflow is a purpose-built UI that no one naturally gravitates toward. Adoption suffers because the tool is not where people already spend their time.

None of these approaches let humans and AI agents collaborate in the messaging thread the human already uses -- they all require the human to adapt to the agent interface, not the other way around.

---

## 4. Product Mechanics

Praxos is a messaging workspace that embeds AI agents into the channels where users already communicate. Core mechanics:

**Multi-channel presence:** Praxos operates natively within iMessage/SMS, WhatsApp, Telegram, and Slack. A user can message Praxos directly in their existing thread; there is no separate app to install.

**Task initiation and question answering:** Users can kick off new tasks connected to backend workflows or ask questions -- with the agent responding directly in the messaging thread. This enables both proactive automation and reactive assistance.

**Team coordination in Slack:** In the Slack surface, Praxos functions as a command center for the team -- enabling search and summarization across channels, content creation, task kickoff, and Q&A. This positions it as a shared team resource rather than a personal assistant.

**Voice input via WhatsApp:** The WhatsApp integration supports voice notes, which lowers the input friction for users who prefer to speak rather than type -- particularly relevant in mobile-first and non-English-speaking markets.

**Workspace model:** The "messaging workspace for people and AI agents" framing suggests a management layer where teams can see which agents are running, what they have been asked to do, and what they have produced -- sitting above the individual channel integrations.

---

## 5. Key Wedge and Differentiation

The wedge is **channel ubiquity combined with a unified agent backend**. Praxos's differentiation is not in any single channel -- it is in the abstraction layer that allows the same agent logic to be deployed across all of them simultaneously. A business that deploys Praxos once gets agents that respond to WhatsApp messages from customers, Slack messages from employees, and SMS messages from field workers -- without building separate bots for each.

Specific differentiators:

- **No new app required:** Agents live where users already are, which radically reduces the behavioral change required to adopt AI assistance.
- **Human-agent coexistence:** Unlike pure chatbots that replace humans, Praxos is framed as a workspace where humans and agents work together -- a positioning that fits enterprise workflows where agents augment rather than replace.
- **Conversational instruction model:** Users describe what they want in natural language in a messaging thread, rather than configuring workflows in a visual builder.
- **Voice support:** The WhatsApp voice note integration is a meaningful differentiator in markets where voice is a primary input modality.

The long-term moat comes from becoming the trusted messaging endpoint for AI agents -- accumulating integrations, enterprise relationships, and workflow data that make switching costly.

---

## 6. Customer Profile

**SMB and mid-market businesses deploying AI to customers:** Companies that want to put AI agents in front of customers via WhatsApp or SMS without building custom bots. Examples include e-commerce brands, financial services, healthcare practices, and real estate agencies.

**Teams using Slack as their operating system:** Knowledge-worker teams where Slack is the primary coordination layer -- startups, tech companies, agencies. Praxos as a Slack-native agent reduces the need to context-switch to separate AI tools.

**Operations and field-service businesses:** Workers in construction, agriculture, logistics, or retail who communicate primarily via SMS or WhatsApp and need to trigger workflows or get information without a laptop interface.

**Founders and small operators:** The "assistant in your pocket" positioning on the SMS and WhatsApp pages suggests an individual use case -- a solo founder or operator who wants an AI assistant without switching to a new app.

The Miami location is notable: it positions Praxos near the Latin American diaspora and enterprise market, where WhatsApp penetration is extremely high and where the value of a messaging-native AI agent is more immediately obvious than in the US enterprise market.

---

## 7. Business Model and Pricing

No public pricing is available. Likely models include:

- **Per-seat or per-agent subscription:** Charging businesses for each active AI agent deployed through Praxos, or per user in the workspace.
- **Message volume or API call pricing:** Usage-based billing tied to the volume of agent interactions processed across channels.
- **Platform fee plus channel add-ons:** A base workspace subscription with additional fees for premium channel integrations.

The WhatsApp Business API pricing model (Meta charges per conversation) creates a structural cost layer that Praxos must factor into margins. Managing this well -- or moving to a flat subscription that absorbs variable costs -- is important for unit economics clarity.

---

## 8. Competitive Landscape

| Competitor | Gap vs. Praxos |
|---|---|
| Intercom or Drift | Structured chatbots; scripted flows; not agentic; web chat focused, not multi-channel messaging |
| ManyChat | WhatsApp and Instagram bot builder; template-based; not agentic reasoning |
| Slack built-in AI | Single-channel; Slack-specific; does not unify across SMS, WhatsApp, Telegram |
| Twilio AI | Infrastructure layer; requires developer implementation; not a turnkey workspace |
| Custom GPT plus Zapier | Fragile; requires per-channel setup; no unified workspace view |
| OpenAI API direct | No channel delivery; developers still need to build the messaging layer |

The risk is that Slack, WhatsApp (Meta AI), and iMessage (Apple Intelligence) each ship native AI agents that make Praxos channel integrations redundant. The counter is that no platform will allow truly agentic, business-customizable AI that connects to external data sources and operates across competing platforms -- Praxos value is precisely the cross-platform neutrality and workspace abstraction above the individual channel.

---

## 9. Expansion Path

**Phase 1 (Current):** Land SMB and mid-market customers in WhatsApp-heavy verticals and Slack-native teams. Establish core agent capabilities and prove the messaging-native interaction model drives adoption over standalone AI tools.

**Phase 2:** Build an agent marketplace or connector ecosystem -- enabling third-party agents (expense tracking, CRM updates, scheduling, customer support) to be deployed through Praxos channels. This mirrors how Zapier became an ecosystem business rather than just an automation tool.

**Phase 3:** Enterprise sales with SSO, audit logging, role-based access, and compliance controls. Large enterprises need governance over AI agents; Praxos can offer that as a managed workspace rather than requiring each agent to implement it independently.

**Phase 4:** International expansion into WhatsApp-dominant markets -- Brazil, India, Mexico, Southeast Asia -- where messaging-native AI has a massive addressable market that US-first products rarely prioritize early enough.

**Optionality:** The messaging workspace for agents positioning is compelling to acquirers building agent orchestration platforms -- Salesforce, ServiceNow, HubSpot -- who want a messaging delivery layer without building from scratch.

---

## 10. What Is Missing from Public Data

- **Revenue and customer count:** No disclosed MRR, customer logos, or enterprise contracts.
- **Agent capability specifics:** What the agents can actually do is vague from public materials -- what integrations exist, what external services agents can connect to, and how customizable the agent behavior is.
- **WhatsApp Business API cost structure:** Whether Praxos absorbs Meta per-conversation fees or passes them through affects unit economics significantly.
- **Differentiation from simple bots:** The technical differentiation between Praxos and simply connecting a language model to a messaging API endpoint is not clearly articulated publicly.
- **Founder go-to-market capability:** Lucas Urbisaia (Harvard Applied Math) and Soheil Sadabadi (Computer Science) suggest strong technical foundations but commercial execution capability is unclear from public data.
- **Enterprise vs. SMB split:** Whether the current customer base is individual/SMB or moving toward enterprise shapes the funding strategy and burn rate implications.
- **Retention metrics:** Whether users are returning to Praxos agents habitually is the critical unknown for messaging-native AI tools.

---

## 11. Founder Interview Questions

1. What is the primary use case driving the most retained users today -- task automation, Q&A, or something else -- and what does week-4 retention look like for users who complete their first agent task?
2. How does Praxos differ technically from a business that just connects an LLM API to a WhatsApp Bot API endpoint -- what is the proprietary layer that customers cannot replicate with a developer in an afternoon?
3. The Latin American WhatsApp market is enormous; is that a deliberate geographic focus, and if so, what does your Spanish-language capability and local market traction look like?
4. WhatsApp Business API charges per conversation from Meta -- how does that cost flow through your pricing model, and what does your gross margin look like at current scale?
5. Slack, Meta, and Apple are all shipping native AI agents within their platforms -- what is your moat argument in 18 months if the primary messaging platforms each have a first-party agent that covers your core use cases?
6. What does your agent customization model look like -- can a business connect Praxos agents to their CRM or database, and if so, how does that integration work technically and who does the setup?
7. You describe Praxos as a workspace for people and AI agents working together -- can you walk me through a specific 10-minute workflow a team runs through Praxos that demonstrates that collaborative model in practice?
8. What is the sales motion today -- inbound, outbound, or product-led growth through individual users who then pull in their teams -- and what is your average deal size and sales cycle length?
9. Are you currently processing any volume through WhatsApp that would give you data on message-to-task conversion rates, and what are those numbers?
10. The founding team is 3 people in Miami with Harvard and CS backgrounds -- who owns product and customer success, and what is the plan for the first non-technical hire?
