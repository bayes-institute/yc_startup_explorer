# Kenobi — Investment Memo

**Batch:** W22 | **Location:** London, UK | **Team:** 3 | **Status:** Active | **Founded:** 2020
**Tagline:** Personalize your landing site for each visitor, in one line of code

---

## 1. Industry Reality and Underlying Pain

Every B2B company's marketing website serves the same static content to every visitor, regardless of who they are. A VP of Engineering visiting a security software site has fundamentally different concerns than a CISO. A startup founder evaluating a payroll tool has different questions than an HR Director at a 5,000-person enterprise. Yet both see the same homepage copy, the same hero headline, and the same call-to-action.

This is not a cosmetic problem — it is a conversion problem with direct revenue consequences. The average B2B website converts between 1% and 3% of visitors. The overwhelming majority of traffic — visitors who had enough intent to seek out the product — leaves without engaging. The root cause is a fundamental mismatch: marketing teams write copy that attempts to be broadly relevant across all ICPs and ends up deeply resonant for none of them. The result is brochure content that describes what the product does without speaking to why it matters to this visitor specifically.

The conventional solution is creating landing page variants by campaign — different pages for different ad audiences, different messaging for different verticals. This works but requires ongoing engineering and marketing resources to maintain. Most companies build a handful of variants and then stop, leaving the long tail of ICP diversity unaddressed.

---

## 2. Why This Problem Deserves a Company Now

Website personalization is not a new idea. Rule-based personalization platforms have existed for years. What changes now is that the combination of visitor identification APIs, real-time LLM inference, and low-latency content delivery makes it economically and technically feasible to generate unique, high-quality content for each visitor on the fly — something that was not possible at scale before 2022.

The specific capabilities that enable this: enrichment APIs (Clearbit, Apollo, Demandbase) can identify a significant percentage of B2B visitors by company, industry, and role from IP address alone. LLMs can generate contextually appropriate, brand-consistent copy in under a second. CDN infrastructure can inject personalized content before the page renders, making the personalization invisible to the visitor.

Kenobi appears to be building on exactly this stack — combining visitor identification, AI research, and real-time content generation into a drop-in solution that requires no engineering investment from the customer.

---

## 3. What Customers Did Before

B2B marketing teams have historically approached the conversion problem through a set of expensive and partial workarounds:

- **Campaign-specific landing pages:** Marketing teams build unique pages per ad campaign or ICP. Effective but not scalable — most companies maintain 5-20 variants, not hundreds. Each variant requires engineering time to build and maintain.
- **A/B testing:** Statistical testing of copy and design variations. Identifies better-performing variants on average but cannot optimize for individual visitor characteristics.
- **Personalization platforms (Mutiny, Optimizely):** Rule-based engines that display different content based on firmographic segments. Require significant setup, ongoing maintenance, and marketing operations expertise. Output is segment-level, not individual-level.
- **Chat-based qualification:** Drift, Intercom, and similar tools let visitors self-select into relevant conversations. Reactive rather than proactive — depends on visitor initiative.
- **Accepting poor conversion rates:** Most B2B companies have simply normalized 1-3% website conversion and focus budget on top-of-funnel acquisition to compensate.

None of these approaches deliver true individual-level personalization at zero marginal engineering cost per visitor.

---

## 4. Product Mechanics

Kenobi's core product mechanic involves five steps:

1. **One-line installation:** A single head tag added to the site markup. No engineering changes to page structure, no content management integration required, no custom backend work.
2. **Visitor identification:** When a visitor lands on the page, Kenobi identifies them — likely through enrichment APIs that match IP address or email to company, industry, role, and other firmographic attributes.
3. **AI research pipeline:** Kenobi researches the identified visitor's context — what their company does, what their role typically cares about, what pain points are relevant to their industry.
4. **Content generation:** Using this context, the AI generates personalized page content — headlines, subheadlines, social proof selection, CTA language — tuned to the visitor's specific situation.
5. **Delivery:** Personalized content is injected into the page, appearing seamlessly to the visitor as if the site was built for them.

**Note on product direction:** The company.yaml describes landing page personalization, while the website currently references "Turn any URL into a fully-fledged design system." This discrepancy suggests Kenobi may have pivoted or added a distinct product line focused on design system extraction. This warrants direct investigation — understanding which product is the current primary focus is essential to evaluating the company.

---

## 5. Key Wedge and Differentiation

The primary wedge is zero-friction implementation. The single head tag installation is the product's most commercially important feature — not because it is technically impressive, but because it eliminates the biggest obstacle to adoption in the marketing tool category: the need for engineering involvement.

Most CRO and personalization tools require 2-8 weeks of engineering time to implement. During that period, marketing champions lose political capital, priorities shift, and deals die. By making installation a one-minute marketing decision rather than an engineering sprint, Kenobi radically compresses the adoption barrier.

The second wedge is generative personalization vs. rule-based segments. Existing tools (Mutiny, Optimizely) require humans to define segments and then manually create or select content for each segment. Kenobi's AI-native approach generates content for any visitor profile without pre-defining segments — which means it handles edge-case visitors (niche industries, uncommon roles) that rule-based systems miss entirely.

The third wedge is the concierge positioning — describing Kenobi as acting as the visitor's concierge, progressing them along the sales journey. This frames the product as an intelligent sales layer, not just a marketing optimization tool.

---

## 6. Customer Profile

**Primary buyers:** VP Marketing, Demand Generation Managers, Growth Leads, and Revenue Operations at B2B SaaS companies.

**Ideal company profile:** Series A to Series C B2B SaaS with defined ICPs, meaningful inbound traffic, and an active sales team. These companies have a conversion problem they are aware of, budget for marketing tooling, and enough traffic to make personalization economically meaningful.

**Buying trigger:** Poor website conversion rates despite strong top-of-funnel spend, or a head of marketing who has experienced personalization platforms and found them too complex to maintain.

**Anti-persona:** Purely outbound sales-driven companies with minimal inbound traffic, B2C companies where visitor identification is harder, and large enterprises with established personalization technology.

---

## 7. Business Model and Pricing

Pricing is not publicly disclosed. The most natural models for this architecture are:

- **Usage-based (per session or per identified visitor):** Aligns cost with value delivered. Scales naturally with traffic.
- **Platform SaaS with tiered plans:** Monthly or annual license tiers based on monthly unique visitors or identified visitor volume.
- **Outcome-based (share of lift):** Charging a percentage of demonstrable conversion rate improvement. High theoretical alignment with value but operationally complex.

The small team size (3 people) suggests product-led or semi-self-serve go-to-market — consistent with the one-line-of-code installation philosophy.

---

## 8. Competitive Landscape

**Mutiny:** The most direct competitor. Well-funded, established customer base, strong positioning in B2B SaaS personalization. Mutiny uses AI and rules-based personalization. More enterprise-grade but more complex to implement. Kenobi's simpler implementation and AI-first approach are the differentiators.

**Intellimize:** AI-driven website optimization focused on conversion rate lift. Smaller than Mutiny but occupies similar territory.

**Optimizely / VWO:** Traditional A/B testing and personalization platforms. Complex, enterprise-oriented, not AI-native. Losing relevance to AI-native alternatives in the SMB segment.

**Persado:** AI-generated marketing copy platform targeting enterprise. Focuses on email and landing page copy at scale. Not self-serve; large enterprise-only.

**Clearbit / Demandbase:** Visitor enrichment providers. These are upstream infrastructure that Kenobi likely uses, not direct competitors. However, if these platforms build personalization features into their enrichment products, they become a competitive threat.

---

## 9. Expansion Path

**Phase 1 (current):** Landing page personalization for B2B SaaS. One-line installation, AI-driven content generation, conversion rate improvement as the primary value proposition.

**Phase 2:** Full-funnel personalization. Extend the personalization layer from the marketing site to email sequences, in-app onboarding, and ad retargeting. Once Kenobi has identified a visitor and built a model of their context, that signal can be used across the entire customer journey.

**Phase 3:** Design system extraction. The website references "Turn any URL into a fully-fledged design system" as a distinct capability. If Kenobi can extract design tokens, component patterns, and brand guidelines from any website automatically, this is a distinct product for design and engineering teams — potentially a larger market than CRO personalization.

**Phase 4:** Become the intelligence layer for the B2B buyer experience. As the product accumulates data on visitor profiles, content performance, and conversion pathways, Kenobi can offer increasingly sophisticated recommendations on ICP prioritization and messaging architecture.

---

## 10. What Is Missing from Public Data

- **Pivot clarity:** The relationship between the landing page personalization product and the "design system from any URL" capability is unclear. This is the most important unknown before an investment meeting.
- **Visitor identification rate:** What percentage of visitors can Kenobi actually identify with sufficient fidelity to personalize content? Industry benchmarks for IP-based B2B identification are 20-40%.
- **Demonstrated conversion lift:** What are the actual conversion rate improvements Kenobi delivers in customer deployments? This is the core value proposition and its absence from public materials is a flag.
- **Customer count and ARR:** No traction metrics are publicly available.
- **GDPR compliance:** Website personalization using visitor identification in the EU/UK is regulated under GDPR. How does Kenobi handle consent, data residency, and the right to not be profiled?
- **Team composition:** At three people, what is the ratio of product/engineering to sales?

---

## 11. Founder Interview Questions

1. Your company.yaml describes Kenobi as personalized landing pages with one line of code, but your website currently says "Turn any URL into a fully-fledged design system." Which product is the current focus, and what drove that shift?

2. Website visitor identification via IP matching achieves 20-40% coverage in most B2B markets — meaning the majority of visitors remain anonymous. How does Kenobi handle unidentified visitors, and what is your actual identification rate across customer sites?

3. Walk me through a specific customer case study — before Kenobi, what was their conversion rate, what did the personalized content actually look like for a specific visitor type, and what was the measured lift after deployment?

4. Mutiny has raised significant capital and has a multi-year head start in B2B personalization. What do customers who have evaluated both products choose Kenobi for, and where does Mutiny win?

5. You pivoted from Verdn (W22 environmental pledging) into Kenobi. What did you learn from Verdn about building a company that directly shaped how you are approaching Kenobi?

6. GDPR creates real complexity for visitor-level personalization in the UK and EU. How have you structured your data processing to comply with GDPR restrictions on profiling, and have you had a legal opinion on the approach?

7. Your installation is a single head tag — how does the personalization actually render without causing layout shift or impacting Core Web Vitals? Marketers care deeply about page speed scores.

8. What is the current revenue, and which customer segment has shown the strongest willingness to pay and the lowest churn?

9. At a team of three, you are effectively pre-sales. What would you do with a seed round — what are the first three hires and why?

10. If a potential customer says "we built this ourselves in two weeks with a prompt and Clearbit," what is your response — what does Kenobi provide that a DIY solution cannot replicate?
