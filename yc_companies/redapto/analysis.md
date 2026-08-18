# Investment Memo: Redapto

**Batch:** F25 (Fall 2025)
**Category:** Enterprise AI / Customer Support Automation
**Stage:** Pre-seed / Seed
**Location:** San Francisco, CA
**Team Size:** 2
**YC Group Partner:** Garry Tan

---

## 1. Industry Reality and Underlying Pain

Customer support is one of the largest labor cost centers in enterprise companies, and it remains stubbornly resistant to full automation despite decades of investment in CRM systems, help-desk software, and rule-based bots. The core problem is not volume -- it is quality degradation at scale. Support teams handle thousands of distinct issue types, and the resolution accuracy of their responses decays as ticket volume grows, agents turn over, and product complexity compounds. Existing tools (Zendesk, Intercom, Salesforce Service Cloud) provide workflow scaffolding but do not improve the quality of answers being delivered. Rule-based bots and static knowledge bases go stale within weeks. First-generation LLM deployments for support improved initial response quality but introduced a new problem: they do not learn from their own errors. When an AI gives a wrong answer or an agent overrides a bot response, that correction is not captured and used to improve future responses. The system stays flat. Support organizations sit in a costly equilibrium -- they cannot fully automate because the AI is not trusted, and they cannot fully staff because headcount costs are prohibitive.

---

## 2. Why This Problem Deserves a Company Now

Three convergent forces make this the right moment. First, frontier LLMs are now capable of multi-turn reasoning over large knowledge bases, meaning the raw material for high-quality automated responses exists. Second, enterprises have crossed a threshold of AI acceptance: they are no longer asking whether to deploy AI in support, but how to make it reliable enough to reduce human escalations. Third, the feedback loop problem -- the inability to learn from corrections in production -- is newly solvable through RLHF-style preference data collection, retrieval-augmented generation fine-tuning, and structured conversation outcome labeling. Redapto frames this as building "self-improving systems." A company that closes the loop between human override and model improvement creates compounding defensibility that static bot vendors cannot replicate.

---

## 3. What Customers Did Before

Before Redapto, enterprise customer support teams managed quality through human supervision: QA teams reviewed agent conversations, team leads provided corrective coaching, and product specialists updated static knowledge bases manually. When AI tools were deployed, corrections and overrides were logged in CRM notes that were rarely analyzed systematically. The default for AI-assisted support was to treat every interaction as independent -- there was no memory of what went wrong and no mechanism to prevent the same error from recurring. Companies with resources built custom fine-tuning pipelines, but this required significant ML engineering investment that most support organizations do not have.

---

## 4. Product Mechanics

Redapto builds self-improving AI systems for customer support teams. The core thesis: capture every instance where a human agent corrects, overrides, or improves on an AI-generated response, and use that signal to continuously improve the underlying model or retrieval system. The product likely involves: (1) an AI-powered response generation layer integrating with existing help-desk platforms; (2) a feedback capture mechanism identifying when and how human agents diverge from AI suggestions; (3) a continuous improvement engine incorporating corrections into updated prompts, retrieval rankings, or fine-tuned model weights; (4) analytics dashboards surfacing error patterns and improvement trajectories. The product is designed to become more accurate the more it is used -- a genuine flywheel dynamic.

---

## 5. Key Wedge and Differentiation

The wedge is the feedback loop. Almost every customer support AI tool today is static: it takes a knowledge base as input, generates responses, and stops there. Redapto learns from production corrections. This is structurally superior because: (a) it improves over time without requiring customers to manually update knowledge; (b) it captures tacit expert knowledge embedded in agent overrides; (c) it creates switching costs -- the longer a customer uses the product, the more it has learned about their specific policies, tone, and edge cases. The secondary differentiation is founder Anirudh Pupneja having built the Generative AI platform at Coinbase -- a compliance-heavy, high-volume, technically sophisticated environment that directly parallels enterprise support requirements.

---

## 6. Customer Profile

The natural first customer is a mid-to-large enterprise with high support ticket volume, meaningful human oversight of AI responses today, and measurable cost pressure on headcount. Ideal verticals include fintech (regulatory complexity similar to Coinbase), e-commerce, SaaS, and telecom. The buyer persona is likely VP of Customer Experience or Chief Customer Officer, with IT/engineering involvement for the integration layer. Companies with 50+ support agents and an existing AI chatbot deployment that is underperforming are the highest-conversion prospects.

---

## 7. Business Model and Pricing

No pricing is publicly disclosed. The most likely model is a SaaS subscription priced per seat (support agent), per conversation volume, or as a percentage of support cost savings delivered. Enterprise AI tools in this space typically command 0-200K ARR for mid-market accounts and 00K+ for large enterprise. A value-based pricing component tied to measurable resolution rate improvement or escalation reduction would align incentives and support premium pricing. At F25 with a team of 2, the company is likely in design partner / early customer stage with pricing still being established.

---

## 8. Competitive Landscape

The customer support AI space is crowded: Intercom (Fin), Zendesk AI, Salesforce Einstein, Freshdesk Freddy, Ada, Forethought, Decagon, and Sierra all compete in some form. Static-bot incumbents have distribution advantages and existing enterprise contracts. AI-native startups are moving upmarket with sophisticated LLM integrations. Redapto must demonstrate that the self-improvement loop produces measurably better resolution rates to justify switching. The key risk is that larger players build similar feedback loops -- Intercom and Zendesk are investing heavily in AI capabilities.

---

## 9. Expansion Path

The natural expansion is from reactive support (answering inbound tickets) to proactive support (predicting and preventing issues). A system that learns what goes wrong accumulates a rich dataset of failure patterns usable to surface product bugs, training content gaps, and onboarding friction points. Redapto could expand from a support tool into a broader customer intelligence platform. Horizontal expansion across other enterprise communication channels (sales, onboarding, customer success) is possible once the self-improvement engine is proven in support.

---

## 10. What Is Missing from Public Data

Critical information gaps: (1) whether they have paying customers or only design partners; (2) the specific technical architecture of the self-improvement loop -- prompt engineering, RAG re-ranking, fine-tuning, or RLHF; (3) the integration approach with existing help-desk platforms (native plugin vs. API layer); (4) measured improvement in resolution accuracy from the feedback loop in real deployments; (5) unit economics and sales cycle length; (6) what the tagline "Enterprise AI Transformation Platform" encompasses beyond customer support.

---

## 11. Founder Interview Questions

1. What is the exact mechanism by which the system improves -- are you fine-tuning model weights, updating retrieval indices, adjusting prompts, or some combination, and how long does it take for a correction to propagate into improved responses?
2. How do you capture the signal that a human override represents a superior answer versus a personal preference that should not generalize -- and how do you prevent the system from learning bad habits from outlier agents?
3. You launched with a focus on customer support -- is this the permanent vertical focus, or a wedge into a broader enterprise AI transformation vision, and where do you see the product in 3 years?
4. What does the integration layer look like -- are you sitting on top of Zendesk/Salesforce/Intercom, or replacing the underlying ticket management system?
5. How do you measure and demonstrate ROI to a prospect before they commit -- do you have a benchmark study or a trial deployment model?
6. What is the biggest technical challenge you have encountered in making the feedback loop reliable at scale, and how have you solved it?
7. Your founder background is in building the GenAI platform at Coinbase -- what specific insight from that experience shaped how you built Redapto architecture?
8. Who are your first design partners, what vertical are they in, and what improvement metrics have you seen in production?
9. In a market with well-funded incumbents (Decagon, Sierra, Intercom Fin), what is your go-to-market advantage -- and do you plan to win through a technical edge, pricing, or a different distribution channel?
10. Garry Tan is your group partner -- how has YC shaped your thinking on prioritization between deepening the support-specific product and broadening to a platform play?
