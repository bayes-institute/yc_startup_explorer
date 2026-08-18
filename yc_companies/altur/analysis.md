# Altur — VC Analyst Investment Memo

**YC Batch:** S25 | **Location:** Mexico City, Mexico | **Category:** AI / Voice Agents / Fintech / Debt Collection
**Team:** 5 | **Founded:** 2023 | **Website:** https://altur.io/
**Data Confidence:** Medium-High — Documentation site and blog crawled with substantive product detail; customer case study available (R2 across 5 countries); early-stage but with meaningful operational data.

---

## Industry Reality and Underlying Pain

Debt collection is one of the most labor-intensive, expensive, and emotionally fraught operations in the financial services industry. Banks, credit card companies, consumer lenders, and buy-now-pay-later providers maintain large collections departments that spend the majority of their time making outbound phone calls to past-due customers — most of whom do not answer. Industry data consistently shows that collections contact rates run 10-20% on the first attempt, requiring multiple call attempts across days and weeks to reach a meaningful percentage of delinquent customers. In Latin American markets, the challenge is compounded by high call volume needs, lower labor productivity per agent due to non-standardized processes, and the growing importance of WhatsApp as a primary communication channel alongside voice.

The economics of traditional debt collection are brutal. A collections call center needs a large headcount of agents, supervisors, quality assurance staff, and training coordinators. Call center attrition in collections is extremely high — the job is emotionally taxing, pay is low, and many agents cycle out within six months. Training a new agent to effectively handle collections conversations takes weeks. All of this results in a cost structure where collections operations are expensive but critically important — uncollected debt is a direct hit to a financial institution's bottom line. A bank with a 2% non-performing loan rate on a $1 billion loan book is looking at $20 million in potentially lost principal, making even marginal improvements in collection rates worth tens of millions of dollars.

The AI opportunity is straightforward: an AI voice agent can make calls 24/7 without fatigue, maintain a perfectly consistent script and negotiation framework, handle simultaneous campaigns across thousands of accounts, and cost a fraction of human agent labor. For routine early-stage collections (30-60 days past due, where debtors are often reachable and willing to pay if properly engaged), AI agents can handle the full conversation including payment arrangements without escalation to a human.

## Why This Problem Deserves a Company Now

Three enabling conditions converged in 2023-2025 to make AI voice agents for debt collection viable. First, voice AI quality has crossed a threshold: text-to-speech and speech-to-text systems are now good enough in Spanish and English that conversations feel natural rather than robotic, reducing debtor hang-up rates. Second, WhatsApp Business API has matured as a fully programmable channel with high open rates and engagement in Latin America — Altur's omnichannel approach combining voice calls and WhatsApp messages is specifically well-suited to the Latin American communication landscape where WhatsApp penetration exceeds 80% in many markets. Third, the regulatory environment for AI-assisted debt collection is clearer than it was five years ago, with frameworks emerging in Mexico and other Latin American markets that provide a pathway for compliant AI-driven collection operations.

Founder Luis Olave and Pedro Fernandez building from Mexico City is a direct geographic advantage. The Latin American collections market is substantially underserved by technology — most banks in the region still operate heavily manual collections centers. A Mexican-founded company with deep understanding of local regulatory requirements, language nuances, and cultural context has inherent advantages over a US-based competitor trying to localize.

## What Customers Did Before

Before Altur, Latin American financial institutions ran collections operations with large human call centers supplemented by basic auto-dialers (robodialers that handle outbound dialing but connect to human agents for conversations). More sophisticated institutions used IVR (interactive voice response) systems for initial contact, but IVR systems are limited to simple yes/no interactions and cannot handle the nuanced negotiation required for payment arrangements. Some institutions used WhatsApp Business manually — agents responding to inbound messages during business hours — without automation. The result was high labor costs, low contact coverage (unable to reach all delinquent accounts), inconsistent agent quality, and limited operating hours (human agents work 9-5, while debtors may be reachable at 8pm).

## Product Mechanics

Based on the documentation site and blog, Altur operates as an all-in-one platform for automated debt collection across voice and WhatsApp channels. The product has four core components. AI Agents: autonomous agents that handle complete collections conversations via phone calls and WhatsApp messages, with the ability to escalate to human agents when needed. The agents are trained on debt collection conversation patterns and can negotiate payment arrangements within predefined parameters. Broadcast Campaigns: the ability to configure and deploy outbound collection campaigns with targeting criteria (account aging, balance amount, previous contact history), timing logic, and real-time performance analytics. Unified Inbox: a single interface for human agents to see all customer interactions across channels, enabling efficient human review and escalation handling. Call Monitoring and Analytics: real-time monitoring of AI agent calls with outcome tracking and actionable insights for campaign optimization.

The blog provides a specific case study of R2, described as a customer that "cut collections costs by 70% and scaled across 5 countries with AI agents." This is a substantive data point: 70% cost reduction is achievable when AI agents replace the majority of routine outbound contact volume, and scaling across 5 countries demonstrates the platform's multi-market capability. The 5-country scale implies Spanish-language capability across multiple national regulatory environments.

## Key Wedge and Differentiation

Altur's primary wedge is being purpose-built for debt collection in Latin America, combining voice and WhatsApp in an omnichannel platform that matches the communication preferences of the target debtor population. This is not a generic conversational AI platform bolted onto collections — it is a platform with collections-specific workflows, compliance frameworks, and outcome metrics built in. The combination of voice and WhatsApp is particularly valuable because many Latin American debtors are more responsive to WhatsApp messages than phone calls, enabling a multi-touchpoint strategy that conventional collections call centers cannot efficiently execute.

The R2 case study (70% cost reduction, 5 countries) is the most concrete competitive proof point available. Tyler Bosmeny as group partner at YC — who built and sold Clever, a school technology platform — brings go-to-market expertise in selling to institutions with long procurement cycles, relevant for bank enterprise sales.

## Customer Profile

The primary customer is financial institutions operating collections departments: banks, consumer finance companies, credit card issuers, and buy-now-pay-later providers. In Latin America, this includes large regional banks (Bancolombia, Banorte, Banamex/Citibanamex, Nubank, Mercado Crédito) as well as smaller fintechs that are originating consumer credit and need collections infrastructure. The buyer is the Head of Collections or VP of Operations — someone who controls the collections department budget and is measured on recovery rates and cost per peso collected. The R2 case study suggests Altur has at least one significant multi-country enterprise customer deploying the platform at operational scale.

Collections technology purchasing in financial services involves compliance review, security assessment, and legal review of the AI agent's conversation scripts and escalation logic. The sales cycle is longer than typical SaaS but the contract values are correspondingly larger.

## Business Model and Pricing

Pricing is not publicly disclosed. Based on the product category and customer segment, Altur likely charges on a per-minute or per-conversation basis for AI agent calls and WhatsApp messages, possibly with a platform fee for access to the campaign management and analytics tools (inference). Per-minute pricing for AI voice is standard in the category — comparable platforms charge $0.05-0.25 per minute for AI calls depending on quality and features. A financial institution running 100,000 outbound AI collection calls per month at an average of 2 minutes per conversation at $0.10/minute would generate $20,000/month per client — significant contract value that scales with the client's portfolio size. There may also be performance-based pricing tied to recovery rates, which would align incentives with customer outcomes.

## Competitive Landscape

The AI debt collection space is a competitive but early market. US-focused competitors include Skit.ai, Prodigal (AI for collections analytics rather than full conversation handling), Morphic (voice AI for collections), and various conversational AI platforms (Twilio, Bland AI, Retell AI) that can be configured for collections use cases. In Latin America specifically, the competitive landscape is less developed — most banks use legacy dialers from Genesys, Avaya, or Aspect combined with human agents, not AI-native collection platforms. The omnichannel (voice plus WhatsApp) positioning is differentiated versus pure-voice competitors. The collections-specific training and compliance framework, versus generic conversational AI tools, is the most defensible differentiator against low-cost generic alternatives.

## Expansion Path

The natural expansion from Mexico/Latin America is geographic: Colombia, Brazil, Peru, and other large Latin American consumer credit markets. Brazil requires Portuguese capability, which is a meaningful additional investment. The 5-country scale demonstrated by R2 suggests Altur's platform is already multi-market. A second expansion dimension is moving from early-stage collections (30-90 days past due) to later-stage collections (90+ days, where more complex negotiation and legal considerations apply) and potentially into specialized categories like mortgage collections or commercial debt. A third expansion is product depth: adding AI-powered prioritization (deciding which accounts to contact first based on recovery probability models), and potentially building analytics products that generate portfolio-level insights from collections data.

## What Is Missing from Public Data

Pricing structure is not publicly disclosed, making it impossible to estimate revenue from the R2 case study. The total number of financial institution customers beyond R2 is unknown. The regulatory compliance framework for AI debt collection in each market where Altur operates is not detailed publicly — this is a critical question since debt collection is heavily regulated in most jurisdictions and AI agents must be compliant with local laws (TCPA in the US, equivalent frameworks in Latin American markets). The technical approach to Spanish language quality across different national dialects and slang is not addressed. Current ARR and growth trajectory are not disclosed.

## Founder Interview Questions

1. The R2 case study claims 70% cost reduction across 5 countries. Can you detail what R2's collections operation looked like before Altur — headcount, technology, contact rates — and what it looks like now?
2. Debt collection is heavily regulated in every market. How do you ensure your AI agent's conversations comply with local debt collection laws in Mexico, Colombia, Brazil, and other markets you operate in?
3. What is your current customer count beyond R2, and what is the typical profile — bank, fintech, BNPL?
4. Voice AI in Spanish needs to handle significant dialectal variation (Mexican, Colombian, Argentine, Brazilian Spanish vs. Portuguese). How do you handle regional language variation in your agent training?
5. What is your pricing model — per minute, per conversation, per account, or platform fee? And what is a typical monthly contract value for a mid-sized bank customer?
6. WhatsApp Business API access is controlled by Meta and has had availability issues for high-volume commercial users. How do you manage that dependency, and what happens if Meta restricts your API access?
7. How do your AI agents handle debtors who dispute the debt, claim financial hardship, or require legal disclosures? What is the escalation framework?
8. What is your current ARR and MoM growth rate? What has been your primary customer acquisition channel?
9. The Latin American consumer credit market has periods of significant NPL spikes (economic downturns, COVID). How does your business perform during a credit cycle downturn when banks are cutting costs — is this a tailwind or headwind?
10. Large collections BPO companies (Atento, Teleperformance) compete for the same budgets by offering outsourced human collections. How do you position against them in the sales process?
