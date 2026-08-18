# Floworks — Investment Memo

**Batch:** W23 | **Stage:** Early Growth | **Location:** Bengaluru, India | **Team:** 20
**Website:** https://floworks.ai | **Sector:** Generative AI / Sales Automation / AI Employees

---

## 1. Industry Reality and Underlying Pain

Outbound B2B sales development is one of the highest-cost, lowest-retention functions in modern business. Sales Development Representatives (SDRs) spend the majority of their time on activities that are fundamentally information-processing tasks: researching target accounts, identifying the right contacts, personalizing outreach messages, sending follow-ups, handling initial replies, and booking calendar slots for Account Executives. These tasks require intelligence and pattern recognition but not the strategic judgment that actually closes deals.

The economics are punishing. An SDR in the US costs $60,000-80,000 per year in salary alone, plus benefits, management overhead, and the cost of ramp time (typically 3-6 months before full productivity). Annual SDR turnover exceeds 35% in many organizations. For every dollar spent on SDRs, a large fraction goes to recruiting, onboarding, and replacing people — not to generating pipeline. And despite this expense, most SDRs are bottlenecked on output: a high-performing SDR reaches perhaps 150-200 prospects per week with meaningful personalization. The demand for more pipeline always exceeds supply of SDR capacity.

Simultaneously, buyers have grown more resistant to generic outreach. Response rates to mass cold email campaigns have collapsed over the past five years. Personalization at scale — understanding each prospect's specific situation, industry, recent news, and pain points — is the only way to break through. This is precisely the kind of synthesis task where AI, with access to large web data sets and strong language generation, can dramatically outperform human SDRs in speed and breadth.

---

## 2. Why This Problem Deserves a Company Now

The convergence of large language models, function-calling capabilities, and web data APIs in 2022-2024 made AI SDRs technically feasible for the first time. Prior to GPT-4-class models, automated outreach tools could personalize based on simple templates (job title, company name) but could not synthesize nuanced, contextually rich emails that read as genuinely researched. The delta in response rates between generic and truly personalized outreach justifies the entire product category.

Floworks adds a specific technical claim: their proprietary function-calling model ThorV2 outperforms both Claude 3 and GPT-4 in function-calling accuracy by 13% and 43% respectively, at less than 40% of the cost and less than 22% of the latency. If validated, this is a meaningful moat — AI SDR products live and die on the reliability of multi-step agent tasks (research, draft, send, respond, book), and function-calling accuracy directly determines whether the agent completes these tasks successfully or breaks mid-workflow.

The India-based founding team also has a structural cost advantage: building and operating a 20-person AI company from Bengaluru costs significantly less than a comparable team in San Francisco, enabling more runway from equivalent capital and potentially reaching profitability at lower revenue thresholds.

---

## 3. What Customers Did Before

Sales teams trying to scale outbound without proportional headcount growth used hiring more SDRs (the default, expensive, high-turnover solution), mass email tools like Outreach and Salesloft (automating sending at scale but requiring humans to research and personalize), intent data platforms like 6sense and Bombora (improving targeting but not personalization), early AI writing tools (drafting assistance still requiring human research input and review), and outsourced SDR firms (offering lower cost but typically producing generic high-volume outreach with poor personalization).

None of these solutions offered fully autonomous end-to-end pipeline generation: find prospects, research them deeply, write personalized emails, follow up, handle replies, and book meetings — without human involvement at each step.

---

## 4. Product Mechanics

Floworks operates a suite of three AI employees.

**Alisha (AI SDR):** The flagship product. Alisha autonomously executes the full outbound SDR workflow: ICP research and prospect list generation, deep per-prospect research across 180 web sources, personalized email drafting with contextually rich content referencing specific prospect signals, automated follow-up sequence management, reply handling and conversation management, and meeting booking coordination. The entire workflow is claimed to operate without human involvement. Customers reportedly see 12x output from existing sales teams and the ability to scale to 8-figure revenues with a single Account Executive handling the closed pipeline.

**Ashley (AI Executive Assistant):** Manages calendar, email, and scheduling workflows via natural language commands. Users instruct Ashley to book meetings, reschedule, draft emails, and create notification workflows (e.g., alert me immediately if I receive a reply from a specific person).

**Romona (AI Revenue Operations Manager):** Manages CRM hygiene autonomously — updates deal notes, logs MEDDIC frameworks after calls, generates periodic CRM reports, and ensures data quality without requiring reps to manually update Salesforce or HubSpot.

The underlying engine is ThorV2, a proprietary function-calling model claimed to outperform frontier models on agent task accuracy and cost/latency metrics.

---

## 5. Key Wedge and Differentiation

**Proprietary model (ThorV2):** Function-calling accuracy is the operational reliability of an AI SDR. If Alisha fails mid-workflow — misidentifies a prospect, sends a malformed email, fails to parse a reply — the entire value proposition breaks. Floworks's claim of superior function-calling accuracy directly addresses the most common failure mode of competing AI SDR products.

**Full autonomy vs. AI assist:** Many competitors in the AI SDR space still require human review or input at key workflow steps. Alisha's claim of full autonomy without human involvement — if operationally validated — is a meaningful product advantage that eliminates coordination overhead limiting competitor adoption.

**Suite breadth:** SDR + EA + RevOps in one platform creates cross-sell opportunities and positions Floworks as the AI employee platform for go-to-market functions rather than a point solution.

**Cost structure:** India-based operations enable a lower price point than US-headquartered competitors, making Floworks accessible to growth-stage companies that cannot afford $1,000+/month AI SDR tools.

---

## 6. Customer Profile

**Primary customer:** B2B companies with established sales processes and at least one Account Executive focused on closing, who need to generate or scale outbound pipeline without proportionally increasing SDR headcount.

**Ideal profile:** Series A-C B2B SaaS companies with average contract values of $20,000-$200,000, where outbound pipeline is a primary growth driver and the cost of a US-based SDR team is a meaningful budget line item.

**Secondary customer:** International and emerging market B2B companies where AI SDR economics are even more attractive relative to human SDR costs.

The TechCrunch and Analytics India coverage suggests traction with tech-aware buyers who follow AI developments. The 20-person team suggests the company has reached a revenue level that justifies operations at this scale.

---

## 7. Business Model and Pricing

Floworks's positioning of AI employees as hires suggests a per-agent subscription model. At a price point competitive with human SDRs ($3,000-6,000/month vs. $7,000-8,000/month fully loaded human SDR cost), the value proposition is straightforward.

The India cost base enables Floworks to price at a discount to US-based competitors while maintaining better margins. Common models in the category include per-seat/per-agent subscription (monthly fee per AI SDR deployed), usage-based (pricing per email sent or meeting booked), and performance-based (per meeting booked or opportunity created).

---

## 8. Competitive Landscape

The AI SDR and sales automation market is among the most crowded in enterprise AI. Direct AI SDR competitors include Artisan (Ava), 11x.ai, AiSDR, and Regie.ai — Artisan and 11x are well-funded ($11M and $24M respectively) and US-based with strong brand positioning. Research and outreach tools like Clay have emerged as dominant prospect research platforms. Traditional sequencing tools with AI layers (Outreach, Salesloft, Apollo.io) use large existing customer bases to defend incumbency. CRM-native AI from Salesforce Einstein, HubSpot AI, and Microsoft Copilot for Sales add capabilities within existing CRM ecosystems. RevOps AI from Clari, Gong, and Chorus competes with Floworks's Romona product.

Floworks's differentiation must rest on ThorV2 model superiority and the full-autonomy claim — both requiring independent validation to be credible competitively.

---

## 9. Expansion Path

**Near-term:** Deepen product reliability for Alisha's core outbound workflow, accumulate meeting-booked and pipeline-generated metrics that create undeniable ROI case studies, and expand US customer acquisition through partnerships with CRM providers and intent data vendors.

**Medium-term:** Expand the AI employee suite — additional GTM roles (Customer Success AI, Partnership Development AI) follow naturally from the established architecture. Each new AI employee type represents a new product line with the same underlying infrastructure.

**Long-term:** Floworks's ambition appears to be the operating system for AI employees in GTM functions. If ThorV2 proves to be a genuinely superior agent engine, it could be licensed to adjacent categories beyond sales. The research on ThorV2 being published suggests potential to position as an AI research/model company, not just a vertical application.

**Geographic expansion:** India is an enormous market for sales automation given the scale of IT services companies with massive sales teams. Floworks's home market and cost structure position it well for regional dominance before US expansion.

---

## 10. What Is Missing from Public Data

- **ThorV2 independent validation:** Performance claims (13% better than Claude, 43% better than GPT-4 at function calling) are published on the company's own research page. No independent benchmarking or peer review is publicly available.
- **Meeting booked metrics:** Customer results (12x output, "8-figure revenues with single AE") are marketing claims without supporting data, customer names, or methodology.
- **Revenue and ARR:** No public figures. 20-person team in Bengaluru suggests meaningful revenue but exact scale is unknown.
- **Reply rate benchmarks:** The core KPI for an AI SDR is reply rate on cold outreach. Floworks does not publish this versus human SDR baselines.
- **Churn and retention:** AI SDR products often see churn when customers find that AI-generated emails produce deliverability issues or spam flag triggers. Floworks's retention metrics are unknown.
- **US customer penetration:** Proportion of revenue from US vs. India/international markets is unknown.

---

## 11. Founder Interview Questions

1. You claim ThorV2 outperforms Claude 3 and GPT-4 at function calling by 13% and 43% respectively — can you share the benchmark methodology, the specific tasks measured, and whether any external parties have validated these results?

2. "Full autonomy without human involvement" is a strong claim — what is the actual human-in-the-loop rate today, and in what situations does Alisha escalate to a human or fail a task?

3. What is your average reply rate for Alisha-sent cold outreach versus human SDR benchmarks, and how does deliverability hold up across email service providers at scale?

4. Can you share specific customer case studies — company name, use case, pipeline generated, and ROI measured — that demonstrate the "12x output" and "8-figure revenue with single AE" claims?

5. The AI SDR market is extremely crowded with well-funded competitors including Artisan and 11x.ai — what is the specific feature or performance dimension where you reliably win competitive evaluations?

6. What is your current ARR and month-over-month growth rate, and how is revenue distributed across the three products (Alisha, Ashley, Romona)?

7. Email deliverability is a critical operational risk for AI SDR products — how do you manage domain reputation, sending limits, and spam filter avoidance at scale across many customer domains?

8. Sarthak's background is in e-commerce and logistics in India, and Sudipta's is in quantitative finance and AI — neither has traditional enterprise SaaS sales experience. How are you building the GTM muscle to sell into US enterprise buyers?

9. What is your customer acquisition cost and payback period, and how do these metrics compare between India-headquartered customers and US-headquartered customers?

10. If a large CRM provider (Salesforce, HubSpot) builds a native AI SDR with deep CRM integration and existing distribution to millions of customers, what is Floworks's response strategy?
