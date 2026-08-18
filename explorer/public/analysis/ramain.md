# RamAIn -- VC Investment Memo

**Batch:** W26 (Winter 2026)
**Stage:** Seed
**Category:** Artificial Intelligence / Robotic Process Automation / Automation
**Location:** San Francisco, CA
**Team Size:** 4
**Funding Raised:** Not publicly disclosed

---

## 1. Industry Reality and Underlying Pain

Enterprise operations are riddled with brittle, human-dependent workflows that span applications which were never designed to talk to each other. The global Robotic Process Automation (RPA) market is valued at roughly $3-4B annually and growing at 20%+ CAGR, yet penetration of the total addressable opportunity remains low because traditional RPA tools (UiPath, Automation Anywhere, Blue Prism) require expensive implementation projects, fragile scripts that break with every UI update, and months of professional services work before any automation is live. The result: most repetitive operational work -- copying data between portals, checking legacy system dashboards, filling forms across browser tabs -- continues to be done manually by workers earning $40,000-$80,000/year in low-wage markets or offshore BPOs.

The core pain is dual: (1) businesses have thousands of repetitive UI-level tasks that do not have APIs and never will, because the underlying systems are old, proprietary, or third-party; and (2) the existing tools to automate these tasks require specialized technical knowledge, significant upfront investment, and ongoing maintenance when UIs change.

---

## 2. Why This Problem Deserves a Company Now

The convergence of computer-use AI models (GPT-4o, Claude with computer use, Anthropic's API for visual UI interaction) and multimodal reasoning makes it tractable for the first time to have agents that can look at a screen, understand its context, and take appropriate action -- without hand-coded selectors or click-paths. This is categorically different from traditional RPA, which required brittle XPath or CSS selectors tied to specific UI layouts.

Additionally, the enterprise appetite for AI-driven automation is at an all-time high following the LLM moment of 2023-2024. Budget holders are actively seeking to automate operational labor, and the bar for a working demo is lower than it has ever been.

---

## 3. What Customers Did Before

1. **Traditional RPA (UiPath, Automation Anywhere):** Expensive implementation projects, months of setup, brittle scripts that break with UI changes, high total cost of ownership.
2. **Manual labor / BPO:** Offshore teams handling repetitive browser tasks. Works but does not scale without headcount.
3. **Internal engineering work:** Building custom scrapers or integrations. Requires developer time and ongoing maintenance.
4. **No automation:** Accepting the operational inefficiency as a cost of doing business.

---

## 4. Product Mechanics

RamAIn positions itself as an Agentic Process Automation (APA) platform -- a next-generation RPA that uses visual AI rather than brittle selectors. The product workflow:

1. **Describe or demonstrate:** User describes a task in natural language while the agent watches a browser stream, or the user demonstrates the workflow directly.
2. **Workflow compilation:** The agent compiles the demonstration into a reusable workflow graph with identifiable steps, exception paths, and input/output nodes.
3. **Edit and configure:** User adjusts saved steps, sets inputs, triggers, and API access before publishing.
4. **Deploy as composable API:** The workflow becomes a self-healing, self-evolving API endpoint that can be triggered programmatically.
5. **Session management:** Every workflow runs in a controlled virtual browser with live view, replay, and clean session boundaries. Login state, cookies, and proxy routing are persisted.

The platform claims 70% cost reduction vs. traditional RPA and handles document processing (invoices, forms, contracts) in addition to UI automation.

---

## 5. Key Wedge and Differentiation

- **Natural language creation:** Describing a task in plain language (or demonstrating it once) vs. months of RPA configuration is the primary wedge. Time-to-automation is reduced from months to minutes.
- **Self-healing:** Visual AI-based agents are less brittle than selector-based RPA because they understand UI context rather than relying on specific element IDs. A UI change that would break a UiPath robot may be tolerated by a model that understands what a button looks like and what it does.
- **No API requirement:** Works across any interface that can be seen -- legacy ERP systems, government portals, insurance platforms, proprietary SaaS -- which is exactly where RPA has always struggled and where API-based solutions cannot reach.
- **Composable API output:** The workflow-as-API model makes RamAIn outputs integrable into any downstream system, increasing stickiness.

The founders bring relevant technical depth: Vansh Ramani co-authored Panorama (world's fastest vector search, merged into Meta FAISS) and published at ICLR; Shourya Vir Jain comes from McKinsey with enterprise sales intuition.

---

## 6. Customer Profile

**Primary:** Mid-market and enterprise operations teams in industries with high volumes of cross-application data work: insurance, logistics, healthcare claims, financial services, government contracting, and e-commerce operations.

**Secondary:** Agencies and software consultancies building automation solutions for clients.

**The sweet spot** is any workflow where: (a) the application has no public API, (b) the task is repetitive and rule-based, (c) volume is high enough to justify tooling, and (d) data accuracy matters enough to require auditability.

---

## 7. Business Model and Pricing

Not publicly disclosed. Likely SaaS with one or more of:
- Seat-based licensing (per automation builder or manager)
- Consumption-based pricing (per workflow run or compute time)
- Enterprise contracts with professional services component

Traditional RPA vendors charge $10,000-$50,000+ per bot license annually. If RamAIn can undercut this dramatically while delivering faster time-to-value, the pricing power is real. The 70% cost reduction claim implies a significant pricing advantage over legacy RPA incumbents.

---

## 8. Competitive Landscape

| Competitor | Approach | Weakness vs. RamAIn |
|---|---|---|
| UiPath | Selector-based RPA, enterprise | Brittle, slow to deploy, expensive |
| Automation Anywhere | Selector-based RPA + AI layer | Legacy architecture, high TCO |
| Microsoft Power Automate | Low-code RPA, integrated with MS stack | Limited to MS ecosystem; still selector-based |
| Bardeen / Relay.app | Browser automation, no-code | Consumer/SMB focus; less enterprise robustness |
| Hyperscience / Instabase | Document processing focus | Narrower scope; not full UI automation |
| AgentQ / Browser-Use | Open-source AI browser agents | Early stage; no enterprise orchestration layer |

The risk is that large players (Microsoft, Salesforce, ServiceNow) build AI-native automation into their own platforms, reducing the need for third-party tools in their ecosystems. However, the long tail of legacy non-Microsoft systems remains a sustainable wedge.

---

## 9. Expansion Path

- **Document intelligence:** Deepen invoice, contract, and form processing as a standalone offering for finance and legal teams.
- **Enterprise orchestration:** Become the orchestration layer across automation tools (connecting RamAIn-built workflows with existing UiPath robots, APIs, and human-in-the-loop tasks).
- **Vertical depth:** Go deep in one industry (e.g., insurance claims, healthcare prior auth) to build domain-specific models that are more accurate than generic computer-use.
- **Marketplace:** Enable third-party builders to publish pre-built workflow templates -- the Zapier/Make model but for enterprise UI automation.

---

## 10. What Is Missing from Public Data

- Specific customer names, contract sizes, or revenue figures.
- Accuracy and reliability metrics for the self-healing claims in production environments.
- How the agent handles CAPTCHAs, MFA, and anti-bot measures on legacy portals.
- Latency benchmarks: how fast does a visual AI-based automation run vs. a traditional RPA bot?
- How the model handles ambiguous or changing UI states -- what the fallback path is.
- Security architecture: where do credentials and session cookies live, and who has access?
- Pricing structure and average contract value.
- Whether the IIT Delhi / McKinsey founding team has direct enterprise sales experience.

---

## 11. Founder Interview Questions

1. Walk me through the most complex production workflow currently running on RamAIn. What is the accuracy rate, and how often does the self-healing mechanism kick in?

2. Traditional RPA vendors have spent decades losing deals to the complexity problem you are solving -- what have you seen in customer pilots that confirms you have actually solved it vs. just pushed the complexity elsewhere?

3. You claim 70% cost reduction vs. traditional RPA -- what is the basis for that number, and is it cost-per-workflow or total cost of ownership including setup?

4. How do you handle anti-automation defenses on legacy portals -- CAPTCHAs, session timeouts, MFA prompts, IP blocking?

5. Microsoft is integrating Copilot into Power Automate and Teams. For enterprise customers already deep in the Microsoft stack, why does RamAIn win?

6. What is your go-to-market motion -- do you sell directly to IT/ops teams, through systems integrators, or through a product-led growth motion?

7. How does your pricing model scale, and what is your average contract value today?

8. Your co-founder background is IIT CS plus McKinsey -- neither is a traditional enterprise SaaS sales background. How are you closing deals and who is in the sales role?

9. What are the failure modes when a website significantly redesigns its UI? How long does it take for a workflow to break and recover?

10. Where does your model run -- cloud, customer VPC, or on-premise -- and how do regulated industries (healthcare, finance) react to having their credential-bearing browser sessions routed through your infrastructure?
