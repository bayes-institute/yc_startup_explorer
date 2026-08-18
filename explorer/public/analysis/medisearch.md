# Investment Memo: MediSearch

**Batch:** S23 | **Stage:** Active | **Location:** London, UK | **Team:** 6 | **Founded:** 2023

---

## 1. Industry Reality and Underlying Pain

Health information is the most-searched category on the internet, yet most of what people find is either dangerously inaccurate or hopelessly generic. Patients turn to Google, Reddit, and WebMD for answers to questions they are afraid or unable to ask their doctor, and they get a mix of SEO-optimized content farms, outdated guidelines, pharmaceutical marketing, and anecdotal forum posts. The consequence is not just confusion: it drives unnecessary ER visits, self-medication errors, delayed care-seeking, and anxiety spirals.

The gap that neither Google nor traditional medical databases fill is a system that provides direct, sourced answers to medical questions at the level of precision that clinical guidance demands, but in plain language accessible to an informed layperson or non-specialist clinician. MediSearch is positioned in this gap.

The problem operates on two sides. On one side, lay health consumers want clear, direct answers to questions like whether they can take ibuprofen with lisinopril or what elevated AST levels mean. On the other, clinicians, nurses, and medical students want rapid access to evidence-based synthesis without reading through entire PubMed papers or UpToDate entries.

---

## 2. Why This Problem Deserves a Company Now

The convergence of large language models with retrieval-augmented generation over curated biomedical literature is precisely what enables MediSearch. Before transformer-scale LLMs with strong reading comprehension, answering medical questions with citation-level sourcing required expensive physician curation or highly constrained decision trees. Neither was satisfying.

The S23 batch timing is appropriate because 2023 was when the consumer market began expecting AI to provide substantive answers rather than links, and the medical information market was overdue for that shift.

Additionally, health information platforms are increasingly regulated and scrutinized for misinformation. A citations-first approach that grounds every answer in published literature is structurally defensible to regulators, payers, and enterprise partners in a way that general LLM answers are not.

---

## 3. What Customers Did Before

Consumers with medical questions previously relied on:
- Google/Bing search: Returns a mix of NHS/Mayo Clinic summaries, WebMD, pharmaceutical sites, and Reddit. Requires the user to synthesize across multiple sources and evaluate credibility themselves.
- WebMD, Healthline, Medical News Today: Content optimized for SEO traffic, not clinical precision. Notorious for catastrophizing symptom presentations.
- Reddit (r/AskDocs, r/medical): Crowdsourced, anecdotal, unverified. High engagement but no accuracy guarantees.
- Symptom checker apps (Ada, Babylon): Narrow decision trees focused on triage rather than explanation.
- UpToDate, PubMed: Designed for clinicians. Paywalled, dense, and require medical training to interpret.

The result was a population that either self-diagnosed badly or avoided seeking information entirely.

---

## 4. Product Mechanics

MediSearch is an AI-powered search engine that takes a natural language medical question and returns a direct answer synthesized from peer-reviewed medical literature, with citations. The MediSearch Pro product adds a personal medical research assistant layer for more complex, multi-step research tasks.

The core technical architecture is retrieval-augmented generation: a biomedical literature index (likely PubMed, Cochrane, clinical guidelines) is queried to surface relevant papers, which are then fed as context to a language model that synthesizes a cited answer. The citations enable users to verify claims and trace back to primary literature.

This architecture has an important safety property: it constrains the model output to the domain of what the indexed literature says, reducing the hallucination risk that makes unconstrained medical LLM outputs dangerous. It also creates a natural trust mechanism, as users can see exactly where each answer comes from.

---

## 5. Key Wedge and Differentiation

MediSearch core differentiation is trustworthiness-by-design. In a market where health misinformation causes measurable harm, the ability to show users exactly which peer-reviewed studies support an answer is a product feature, a regulatory moat, and a business development asset simultaneously.

The key wedge is consumer adoption in a trust-deficit market. People searching for medical information are already dissatisfied with what they find. A product that demonstrably provides better-sourced answers can build adoption in the way that Perplexity did for general search, by making the citation-first experience feel materially superior to link-hunting.

Enterprise differentiation: pharmaceutical companies, health insurance companies, and patient advocacy organizations all need reliable, citable medical information distribution. A citation-grounded platform is dramatically easier to approve for enterprise deployment than one that synthesizes without attribution.

---

## 6. Customer Profile

Two distinct segments:

Consumer: Health-curious individuals, patients with chronic conditions, caregivers. High volume, lower revenue per user in a direct monetization model, but high value for ad-supported or premium subscription approaches.

Professional/Semi-professional: Medical students, nurses, allied health professionals, and non-specialist physicians who need rapid evidence synthesis without the time investment of reading full papers. This segment has higher willingness to pay and greater tolerance for technical depth.

Enterprise (B2B): Pharmaceutical companies (medical affairs, patient education), health insurance companies (member communication), digital health platforms (embedding medical search in their apps), clinical trial companies. This is likely the highest-margin channel.

MediSearch Pro suggests the company is already moving toward premium tiers to serve higher-end professional and enterprise segments.

---

## 7. Business Model and Pricing

No detailed pricing data is publicly disclosed. Likely tiers:

- Free tier: Basic medical question answering, limited queries or features, for consumer acquisition
- Pro/Subscription: Enhanced research assistant capabilities, history, unlimited queries, for professionals and serious health consumers
- Enterprise/API: Embedded medical search for health platforms, pharma companies, insurers

The free-to-pro conversion economics in medical information can be strong if the product captures high-intent users during a health concern when willingness to pay is highest. The API/enterprise channel is where the real revenue ceiling sits.

---

## 8. Competitive Landscape

- Google Health AI / SGE: Google is directly building AI-generated health answers into search. This is the dominant competitive threat. Google has the index, the distribution, and the clinical partnerships.
- Perplexity AI: General-purpose answer engine with citation-first design. Not specifically medical, but competes for the same user behavior. Already at significant scale.
- Ada Health: Narrower in scope (triage vs. research) but occupies similar mindshare.
- UpToDate (Wolters Kluwer): Dominates the clinical professional market. Expensive, clinician-focused, not consumer-accessible.
- OpenEvidence: Direct competitor, also building AI-powered medical literature search for clinicians and researchers.
- Elicit: Research AI focused on scientific literature including biomedical. Competes for the professional/researcher segment.

The consumer health information space is simultaneously large and crowded. MediSearch needs a clear answer to why Google Health plus AI cannot replicate what they do.

---

## 9. Expansion Path

Near-term: Deepen the professional tier. Medical students, nurses, and junior clinicians are an underserved segment between lay person and UpToDate subscriber. A credibly accurate, affordable research assistant for this group has strong network effects as medical students become doctors and recommend to peers.

Medium-term: B2B and enterprise channels. Licensing the underlying medical search engine to telehealth platforms, pharmacy benefit managers, insurers, and pharma medical affairs departments opens a revenue channel that does not depend on consumer subscription growth.

Long-term: Multilingual medical information access. The unmet need for reliable health information is dramatically more acute in non-English-speaking markets and lower-income countries.

Adjacent opportunity: Clinical trial matching, connecting patients asking questions about a condition to relevant trials. This is a revenue model that pharmaceutical companies will pay for.

---

## 10. What Is Missing from Public Data

- Monthly active users and query volume: No public user metrics, making it impossible to assess traction relative to category scale.
- Revenue or ARR: No disclosed figures. The company has been active for 2+ years without a publicized funding round.
- Clinical accuracy validation: No published third-party benchmark comparing MediSearch answers to clinical gold standards.
- Enterprise customer list: Whether any B2B contracts have closed is not publicly visible.
- Regulatory position: Whether the product is classified as a general information tool or clinical decision support, and what regulatory engagement has occurred.

---

## 11. Founder Interview Questions

1. Google SGE is already synthesizing AI health answers in search results. What is your specific, defensible advantage as a standalone product when Google has the index, the distribution, and the AI?

2. How do you measure clinical accuracy, and have you run any independent validation comparing MediSearch answers against physician-verified responses on a standardized benchmark?

3. What are your current user metrics, including monthly actives, query volume, and what percentage of users return within 30 days?

4. What is the breakdown between consumer, professional, and enterprise usage today, and which channel is showing the strongest revenue signal?

5. You have been operating since S23. What does the revenue trajectory look like, and are you default alive at current burn?

6. MediSearch Pro was launched as a personal medical research assistant. What has the conversion rate from free to Pro been, and what is the average revenue per Pro user?

7. How does your literature index stay current? What is your lag time from publication to indexed availability, and how do you handle retractions and guideline updates?

8. Have you had any conversations with pharmaceutical companies, insurers, or digital health platforms about embedding your technology? If so, what has been the main blocker to closing enterprise deals?

9. What is your regulatory classification strategy? Have you sought any formal guidance from FDA or MHRA on whether your product constitutes clinical decision support?

10. OpenEvidence is a direct competitor in the medical literature AI space and reportedly well-funded. How do you think about your technical differentiation from them, and have you seen direct head-to-head competition in any accounts?
