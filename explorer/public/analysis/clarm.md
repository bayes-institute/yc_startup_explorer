# Clarm — VC Analyst Investment Memo

**YC Batch:** P25 | **Location:** Switzerland | **Category:** AI Agents / Enterprise Governance / Regulated Industries
**Team:** 2 | **Founded:** 2025 | **Website:** https://www.clarm.com
**Data Confidence:** Medium — website provides clear product description and compliance positioning; SOC 2, HIPAA, GDPR certified (notable for a 2-person company); no customer count, ARR, or specific customer cases publicly available.

---

## Industry Reality and Underlying Pain

Regulated industries — banks, insurance companies, healthcare organizations, and publicly listed companies — face a specific version of the AI adoption problem that is categorically different from the general enterprise challenge. The general enterprise challenge is productivity: how do we get employees to use AI tools effectively? The regulated industry challenge is governance: how do we adopt AI tools without creating compliance risk, audit liability, or regulatory violation?

For a bank's loan operations team or an insurance company's claims processing team, the risks of an uncontrolled AI tool are existential: if an AI agent gives advice that violates FINRA or OCC guidelines, the organization faces regulatory sanction; if an AI tool generates a response about a patient using unapproved data sources, it creates HIPAA liability; if a publicly listed company's investor relations team uses an AI tool that accesses non-public information, it creates securities law risk. These are not hypothetical concerns — they are the specific objections that compliance officers raise when business units bring AI tools to procurement.

The result is a significant gap: non-technical operators in regulated teams (loan officers, claims adjusters, compliance analysts, patient coordinators) are watching their peers in unregulated industries gain productivity from AI tools while being told by their legal and compliance teams that the available AI products are not approved. The productivity gap compounds over time as regulated teams fall further behind their unregulated counterparts.

The specific technical requirements that create this gap are: source attribution (every AI response must cite exactly which approved document it drew from, so that a regulator can verify the answer), deterministic behavior (the AI must behave the same way given the same inputs, not vary based on probabilistic generation), audit logging (every action the AI takes must be logged for audit purposes, including who ran it, when, on what data, and what it produced), data isolation (the AI must not access unapproved data sources and must stay within the specific document sets that the compliance team has approved), and model optionality (regulated companies want to bring their own AI model — often one that has already been approved by their compliance or procurement process — rather than being locked into a specific model the vendor has chosen).

## Why This Problem Deserves a Company Now

The timing is driven by the maturation of AI agent capabilities. Until 2023–2024, "governed AI" for regulated industries mostly meant chatbots that searched document databases — limited in capability and unlikely to actually displace meaningful work. LLMs are now capable of multi-step agent workflows (looking up information, processing it, taking action, generating structured outputs) that genuinely displace significant administrative labor. This means the regulated industries' adoption problem has become genuinely acute: the productivity gain available from AI is now large enough that regulated teams are feeling the competitive pressure, but the governance gap has not been solved.

Switzerland is an interesting founding location for this product. Swiss financial regulation (FINMA) is among the most stringent in the world, and Switzerland's culture of precision and privacy has produced significant institutional demand for controlled, governable AI tools. A Swiss founding team building for regulated industries has natural early customer access to the strictest regulated customers in the world — FINMA-regulated banks — and if the product works there, it will work anywhere.

The SOC 2 Type II, HIPAA, and GDPR certifications at a 2-person company are remarkable and strategically essential. These certifications are the first question a regulated enterprise compliance team asks when evaluating any software tool, and most early-stage companies cannot answer them. By certifying early, Clarm has removed the primary procurement objection for its target customer.

## What Customers Did Before

Before tools like Clarm, non-technical operators in regulated teams dealt with the AI productivity gap through one of three approaches. First, they used approved but limited tools: the SharePoint search, the internal knowledge base system, the document management software — all of which provided document retrieval but no AI-powered synthesis or multi-step task execution. Second, they used unapproved consumer AI tools (ChatGPT, Bard) in shadow usage — which happens widely in regulated industries despite IT policy and creates exactly the compliance risk the organization is trying to avoid. Third, they waited: they watched their unregulated peers gain productivity while waiting for their legal and compliance teams to approve something.

The shadow AI usage problem in regulated industries is significant. A Goldman Sachs study estimated that over 40% of financial services employees have used unauthorized AI tools for work tasks. Each of these uses creates potential regulatory and compliance liability that the organization doesn't know about and cannot address through a governance framework.

## Product Mechanics

Clarm Atlas enables non-technical operators in regulated teams to build "governed AI coworkers" without code. The product has four core governance primitives: answer citation (retrieval stays within approved document sets and every response cites its source), deterministic primitives (the AI uses rule-based, predictable operations rather than purely generative responses for high-stakes actions), action logging (every query, action, and output is recorded for audit purposes), and model portability (customers bring their own approved AI model rather than using a Clarm-selected model).

The no-code interface allows compliance-approved business users — not IT or data science teams — to build agents that can perform specific regulated workflows. A claims adjuster at an insurance company might build an agent that searches the claims database, applies the relevant policy rules from the approved policy document library, generates a structured determination with cited sources, and logs the entire process for audit. None of this requires the claims adjuster to write code or understand AI — they configure the agent through a visual interface pointing at approved data sources.

The SOC 2 Type II, HIPAA, GDPR, and on-premises deployment options address the data residency and security requirements that regulated enterprises impose before approving any software tool that touches their data. On-premises deployment is particularly important for the most conservative regulated entities (central banks, defense-adjacent organizations) that cannot send any data to cloud infrastructure outside their own control.

## Key Wedge and Differentiation

The governance-first architecture — specifically, the combination of source citation, deterministic primitives, audit logging, and model portability — is Clarm's primary differentiator from general-purpose AI agent platforms (Zapier AI, Make AI, Microsoft Copilot Studio). General-purpose platforms optimize for ease of use and capability breadth; Clarm optimizes for defensibility in regulated environments. The two requirements are in tension: a more governable system is usually less flexible, but for regulated industries, the governance constraint is non-negotiable.

The "bring your own AI model" capability is particularly important for regulated enterprises that have already gone through the internal compliance process to approve a specific AI model. If a bank has approved a specific Claude or GPT-4 deployment through their procurement process, Clarm allows them to use that approved model within the Clarm governance layer — rather than requiring them to start a new procurement process for a Clarm-selected model.

## Customer Profile

Clarm's target customer is a non-technical team within a bank, insurance company, healthcare organization, or publicly listed company that is experiencing the AI productivity gap. The buyer is typically the department head or COO who owns the productivity problem and wants to deploy AI tools, working with the compliance and legal team who owns the governance requirements. The user is the business process operator — the loan officer, claims adjuster, compliance analyst — who runs the governed agents to get their work done faster.

The Switzerland location gives Clarm natural access to Swiss private banks and insurance companies as early customers, which would be the most conservative regulated entities in the world — a high bar that validates the product for less conservative buyers.

## Business Model and Pricing

Clarm is a B2B SaaS company with enterprise subscription pricing. (Inference — no pricing publicly available.) Governance-focused enterprise software for regulated industries typically commands premium pricing relative to general-purpose tools, because the compliance value (reducing regulatory risk) is directly quantifiable. An AML compliance team at a bank that uses Clarm to automate regulatory reporting might have $500,000 of annual manual labor replaced by $100,000 of software spend — a clear ROI case that supports significant pricing. SOC 2, HIPAA, and GDPR compliance-ready software for financial services typically prices at $50,000–$500,000 per year for enterprise customers.

## Competitive Landscape

The governed AI for regulated industries space is nascent. Microsoft Copilot Studio offers low-code agent building but lacks the specific governance architecture (source citation, audit logging, model portability) that regulated enterprises need and is not certified for financial services use in most countries. Glean and Guru provide enterprise knowledge management with source attribution but are not purpose-built for agent workflows in regulated contexts. DataRobot and similar ML governance platforms address model risk management for ML models in production, not the business user-facing agent layer.

The closest direct competitors would be emerging "governance-first AI" companies targeting regulated industries, though none appears to have established significant market presence in the specific no-code, multi-governance primitive positioning that Clarm describes.

## Expansion Path

The natural expansion from Switzerland-based regulated finance customers is to other regulated European jurisdictions (German financial regulation, UK FCA requirements, EU banking regulation post-DORA) and then to the US regulatory environment (OCC, FDIC, FINRA for financial services; ONC and OCR for healthcare). Each jurisdiction has its own regulatory specifics but shares the core governance requirements that Clarm's architecture addresses.

Product expansion toward vertical-specific governance — healthcare-specific HIPAA compliance agent templates, insurance-specific state regulatory reporting agents, financial services-specific FINRA-compliant communications workflows — would deepen the value in each regulated vertical and increase switching costs.

## What Is Missing from Public Data

Customer names, ARR, and customer count are not disclosed. The founding team backgrounds are not described on the website (unusual for a 2-person company — typically founders are prominently featured). The specific AI model integrations supported (which models can be "brought by the customer") are not listed. How the SOC 2, HIPAA, and GDPR certifications were obtained at a 2-person stage — and whether they use a certification partner like Vanta — is not described.

## Founder Interview Questions

1. Your founding team backgrounds are not described on the website — who are you, and what specific experience makes you the right team to build governed AI for regulated industries?

2. You have SOC 2 Type II, HIPAA, and GDPR certification as a 2-person company — how did you achieve this, what was the investment required, and how do you maintain it as you grow?

3. Switzerland-based regulated financial institutions are presumably your first customers — which specific organizations have deployed Clarm Atlas in production, and what are they using it for?

4. The "bring your own AI model" feature is central to regulated enterprise adoption — which models have you integrated, and what does the technical process look like for a customer who wants to use a specific model they've already approved?

5. What is your current ARR, and how many regulated enterprises have signed contracts?

6. The no-code interface for non-technical operators is your core UX proposition — how do you handle the case where a business user builds an agent that is technically governable (follows all the rules) but produces incorrect outputs because they configured it poorly?

7. On-premises deployment is critical for the most conservative regulated entities — what does your on-premises deployment architecture look like, and how do you provide SaaS-like updates and maintenance to an on-premises deployment?

8. Regulated industries have very long procurement cycles — how do you sell into a Swiss private bank that might have a 12–18 month procurement process as a 2-person startup?

9. The AI regulatory landscape is evolving rapidly (EU AI Act, DORA for financial services digital resilience) — how does Clarm's governance architecture position against the specific requirements of the EU AI Act for high-risk AI systems?

10. What is the specific workflow category that generates the most demand from regulated enterprises today — compliance reporting, customer communication, document analysis, or something else?
