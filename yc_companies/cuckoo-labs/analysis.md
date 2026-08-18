# Investment Memo: Cuckoo Labs

**Prepared:** August 2026
**Batch:** YC W25
**Stage:** Pre-seed / Seed
**Location:** Seoul, South Korea
**Team Size:** 2

---

## 1. Executive Summary

Cuckoo Labs is building a real-time AI translation layer for global B2B sales, marketing, and support -- enabling enterprise teams to conduct technical conversations across language barriers in live meetings on Zoom, Google Meet, Microsoft Teams, and in person. With enterprise customers including Snowflake and PagerDuty, and a clear SaaS pricing model at $100/user/month, Cuckoo has validated early product-market fit in the most demanding translation environment: technical discussions requiring industry-specific vocabulary. Founded by two KAIST engineers with strong GTM and engineering pedigrees respectively, the company is pursuing a large and underpenetrated market -- global enterprise communication. The key question is whether Cuckoo can build sufficient defensibility before well-resourced competitors (including the video conferencing platforms themselves) expand into real-time AI translation.

---

## 2. Company Overview

| Field | Detail |
|---|---|
| Founded | 2024 |
| YC Batch | W25 (Winter 2025) |
| Tagline | Real-time AI translator for global sales and marketing |
| Core Offering | AI live translation for B2B sales, marketing, and support meetings; supports 20+ languages; works in Zoom, Google Meet, Slack, Teams, in-person |
| Website | cuckoo.so |
| Industries | Artificial Intelligence, B2B, Sales, Marketing |
| Pricing | $100/user/month (Professional and Teams); Enterprise custom |

Cuckoo targets B2B companies with global sales operations, particularly those selling complex technical products into non-English-speaking markets (especially APAC). The product's differentiation is its ability to rapidly learn the technical vocabulary of a specific customer's business from uploaded documents and keyword lists, producing contextually accurate translations rather than generic language output.

---

## 3. Problem

International B2B sales is structurally broken by language barriers in ways that neither traditional human interpreters nor generic translation tools adequately solve:

- **Real-time translation of technical content is extremely difficult:** Enterprise software, financial products, and industrial equipment have complex, domain-specific vocabularies. Generic translation engines mistranslate technical terms routinely.
- **Human interpreters are expensive, slow to deploy, and inconsistent:** Hiring a professional interpreter for a sales call costs hundreds of dollars per hour, requires advance scheduling, and introduces a third party into a confidential business conversation.
- **Existing AI translation tools are designed for asynchronous content, not live meetings:** Google Translate and DeepL are optimized for text; Zoom's native translation feature is generic and lacks domain customization.
- **The problem is large and growing:** As US software companies expand into APAC, Latin America, and Europe, and as Asian companies expand globally, the frequency and commercial stakes of cross-language sales meetings are increasing.
- **Current workarounds are inadequate:** Relying on English-only calls limits market reach; using bilingual internal staff as impromptu interpreters pulls them out of their primary roles.

The specific insight Cuckoo is exploiting: technical sales meetings require translation that understands your specific product -- not just the language.

---

## 4. Solution and Product

Cuckoo is a live AI interpretation service that joins meetings as a participant and provides real-time, domain-customized translation. The product workflow:

1. **Select languages:** User selects all languages present in the meeting; Cuckoo auto-detects who is speaking which language.
2. **Invite Cuckoo:** Cuckoo joins the Zoom, Google Meet, Slack, or Teams call as a bot participant; also supports in-person meetings via mobile.
3. **Brief Cuckoo:** User uploads documents (product specs, pitch decks, case studies) and provides custom keywords (product names, technical terms, internal glossary). Cuckoo ingests this context before the meeting.
4. **Speak any language:** During the meeting, Cuckoo captures voice, translates with context, and delivers the translation in real time to all participants in their preferred language.

**Key differentiators:**
- **Domain customization:** Instant learning from uploaded documents means Cuckoo translates product-specific terms correctly -- not as literal language translations.
- **Organization-wide dictionary:** Teams plans include shared glossaries, ensuring consistent translation across all reps in an organization.
- **In-person support:** Most competitors are meeting-platform-native only; Cuckoo's mobile support extends to conference booths, client visits, and field sales.
- **Breadth of platform support:** Works across Zoom, Google Meet, Slack, Teams -- covering essentially all major meeting platforms.

---

## 5. Market Opportunity

- **Global language services market:** Approximately $65 billion annually, with the enterprise interpretation segment growing rapidly as AI makes real-time translation economically viable.
- **Global enterprise software sales:** US enterprise software companies collectively derive 40-60% of revenue from international markets. Every global sales team faces the language problem Cuckoo is solving.
- **APAC expansion wave:** APAC is the fastest-growing market for enterprise software; Japan, Korea, China, and Southeast Asia represent hundreds of billions in potential software spend requiring language-bridging tools.
- **AI translation market:** Expected to grow from ~$8B in 2024 to $50B+ by 2030, with real-time and contextual translation being the fastest-growing segments.
- **B2B sales tools market:** The sales technology category is estimated at $30B+ globally; Cuckoo fits naturally into the sales enablement stack.

The serviceable addressable market for Cuckoo's current offering -- companies with active cross-language sales and support motions -- is large. Companies like Snowflake and PagerDuty serve as proof points for the segment: high-ACV enterprise software with global sales teams conducting technical discussions across language boundaries.

---

## 6. Business Model

Cuckoo's pricing is transparent and product-led:

| Plan | Price | Target |
|---|---|---|
| Professional | $100/user/month | Individual sales/marketing/support professionals |
| Teams | $100/user/month (2+ seats) | Teams with frequent cross-language communication |
| Enterprise | Custom | Organization-wide deployment with custom LLMs, SSO, RBAC |

At $100/user/month ($1,200/user/year), Cuckoo is priced comparably to premium sales tools (Gong, Chorus, Salesloft) but with a clearer ROI metric: cost per hour of human interpretation ($300-$600/hour) versus Cuckoo's unlimited usage at $100/month.

**Unit economics:** A global enterprise with 50 salespeople using Cuckoo costs $60,000/year -- less than the cost of 100 hours of professional interpretation services. The value proposition at enterprise scale is compelling.

**Land and expand:** Initial deployment in one regional team, with natural expansion across the global sales, marketing, and support organization as the product proves value.

---

## 7. Traction and Milestones

- **Named enterprise customers:** Snowflake and PagerDuty are referenced as customers -- both are public, high-growth enterprise software companies with global sales operations and strong brand credibility.
- **Testimonial from VP-level buyer:** Seann Gardiner, VP of International Business at Weights & Biases, provides a named testimonial: "It's super simple and works incredibly well." This is a high-signal reference from a relevant buyer persona.
- **YC W25 selection:** Among the competitive cohort of companies accepted in Winter 2025.
- **Pricing established:** A live, published pricing page suggests paying customers and a functioning revenue model.
- **Enterprise tier available:** Existence of the Enterprise tier with SSO, RBAC, audit logs, and custom LLMs suggests conversations with larger organizations.

Note: No press coverage is listed, and specific ARR, customer counts, and funding details are not publicly disclosed as of this memo date.

---

## 8. Team

**Yong Hee Lee (Co-founder, CEO -- GTM)**
First GTM hire at two Korean startups: one in online programming education, one in AI infrastructure. Led international event marketing involving English-speaking speakers at Korean-focused events -- personally experienced the interpretation problem. Studied Electrical Engineering and Science & Technology Policy at KAIST (Korea's leading technical university). His GTM background is directly relevant to Cuckoo's distribution challenge: building a sales motion for an enterprise product from a Seoul base.

**Gunwoo Kim (Co-founder, CTO -- Engineering)**
Built South Korea's fastest-growing ride-hailing app, reaching 1 million users in 9 months -- faster growth than Uber Korea. This is a remarkable engineering and product achievement that demonstrates the ability to build consumer-grade products at scale and speed. Studied Computer Science at KAIST.

**Assessment:** A lean but complementary two-person founding team. Yong Hee's GTM experience and personal experience with the problem they're solving, combined with Gunwoo's demonstrated ability to build high-scale technical products quickly, are appropriate credentials for the current stage. The Seoul base is both an asset (proximity to APAC market) and a potential challenge (enterprise sales in the US and Europe often benefits from local presence).

---

## 9. Competition and Differentiation

| Competitor | Approach | Cuckoo's Edge |
|---|---|---|
| Zoom AI Companion translation | Native Zoom translation feature | No domain customization; generic translation |
| Google Meet real-time captions | Native Google Meet translation | No domain customization; text-only display |
| Kudo / Interprefy | Human interpreter platforms with AI assist | Human-centric model; much more expensive |
| Wordly | AI interpretation platform | Less domain customization; fewer integrations |
| Microsoft Teams translation | Native Teams translation | Platform-locked; no domain customization |

Cuckoo's primary differentiation is domain customization -- the ability to brief the AI on specific product vocabulary before a meeting. This is the single most important quality differentiator in technical B2B sales: generic translation of complex technical concepts is worthless; domain-aware translation preserves technical precision.

The cross-platform support (Zoom + Google Meet + Teams + Slack + in-person) is a significant advantage over native platform features.

---

## 10. Risks and Mitigations

**Risk 1: Platform incumbents build competing translation features.**
Mitigation: This is the defining existential risk. Mitigation depends on Cuckoo building a deep moat in domain customization, organizational dictionary management, and accuracy that platform-native features cannot match without significant investment. Cuckoo should accelerate enterprise relationships and long-term contracts before incumbent features mature.

**Risk 2: Two-person team limits both product development and sales capacity simultaneously.**
Mitigation: YC funding provides runway to hire. The founders' backgrounds suggest both GTM and engineering can scale. However, hiring the next 3-5 people correctly is critical.

**Risk 3: Translation quality in highly technical domains may not yet meet enterprise standards for high-stakes sales calls.**
Mitigation: Named customer testimonials from Snowflake, PagerDuty, and Weights & Biases suggest acceptable quality thresholds have been cleared. The domain briefing mechanism is the primary quality lever.

**Risk 4: Privacy and confidentiality concerns in enterprise sales calls.**
Mitigation: B2B sales teams discuss confidential pricing, competitive strategy, and roadmaps in meetings. Enterprise customers will need clarity on how Cuckoo handles conversation data. The Enterprise tier's mention of NDAs and security checklists suggests this is on the product roadmap.

**Risk 5: Seoul-based team faces time zone and relationship challenges in US enterprise sales.**
Mitigation: A US-based sales hire or GTM partner is likely necessary for enterprise expansion. The YC network provides some bridge into US enterprise buyers.

---

## 11. Investment Recommendation

**Verdict: Conditional Positive -- Strong Early Signal, Platform Risk Demands Speed**

Cuckoo has identified a real and growing problem and has early enterprise validation from credible customers (Snowflake, PagerDuty, Weights & Biases). The domain customization insight is the right differentiator -- technical B2B sales is precisely where generic translation fails and customized translation delivers measurable ROI.

The key concern is timing and moat depth. Zoom, Google, and Microsoft will improve their native translation features; Cuckoo's window to build durable enterprise relationships and switching costs is measured in months to a few years. The two-person team needs to scale aggressively to capture market before incumbents catch up.

Recommended next steps: Validate customer retention and expansion metrics; understand pipeline composition (how many active enterprise prospects, what ACV range); assess the product roadmap for defensibility features (organizational dictionaries, custom model fine-tuning, deep CRM/sales tool integrations); explore whether a US hire or GTM partnership is planned.

---

## 10 Founder Questions

1. **Customer depth:** Beyond Snowflake and PagerDuty, how many paying customers do you have, and what does monthly revenue look like? Are existing customers expanding from individual users to team or enterprise plans?

2. **Translation quality benchmarks:** How do you measure translation accuracy, especially for domain-specific technical content? Do customers report material translation errors in live sales calls, and how do you address them?

3. **Platform risk response:** Zoom, Google, and Microsoft are all investing in AI meeting features including translation. What is your plan if one of these platforms ships a domain-customizable translation feature in the next 12 months?

4. **Data and privacy:** What happens to the audio from meetings processed through Cuckoo? Is audio retained, processed, or logged in any form? How do you handle conversations that include confidential pricing, competitive strategy, or customer data under NDA?

5. **US enterprise sales motion:** Your team is in Seoul. How are you reaching and closing US enterprise customers like Snowflake and PagerDuty? What is the inbound versus outbound split, and is the YC network a material channel?

6. **In-person translation:** You support in-person meetings via mobile. What is the user experience in a physical meeting room? Has in-person seen significant usage relative to online meetings?

7. **Custom LLM offering:** Your Enterprise tier mentions custom AI and LLMs. Are you building the ability for customers to bring their own models, or are you fine-tuning a base model on customer-specific data? What is the technical mechanism for domain customization at the enterprise level?

8. **Interpreter displacement:** Do you position against human interpreters explicitly in sales conversations, or primarily against the "no solution" status quo of English-only calls? Which competitive framing converts better?

9. **APAC expansion versus US depth:** Given your Seoul base and the natural initial traction in APAC, is the primary near-term opportunity in helping US companies sell into APAC, or are you also helping Asian companies sell globally? Which direction has shown more pull?

10. **Long-term vision:** Is Cuckoo a standalone product, or is the longer-term vision to become a platform that manages an organization's entire multilingual communication infrastructure -- including asynchronous content localization, customer support translation, and documentation? How does the current product serve as a wedge for that vision?
