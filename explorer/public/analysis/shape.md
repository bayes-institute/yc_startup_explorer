# Shape - Investment Memo

**YC Batch:** S21 | **Stage:** Seed / Early Growth | **Location:** London, United Kingdom | **Team:** 4 | **Founded:** 2021

---

## 1. Executive Summary

Shape is a London-based AI data analytics company that enables non-technical workers to query databases in plain English, eliminating SQL as a prerequisite for data access. Founded in 2021 and backed by YC Summer 2021, Shape has iterated through multiple product versions and arrived at a mature offering called DataIQ. It generates analyst-quality SQL, produces automatic visualizations, integrates with Slack and Microsoft Teams, and offers an embeddable API for product teams. The product is commercially live with transparent pricing ($49-$499/month plus custom enterprise), SOC 2 Type 1 certified, and built by a founding team that includes four former Meta product and analytics professionals. The central concern is market timing: natural language analytics has become one of the most crowded AI application categories, and four years post-YC with no disclosed external funding suggests either sustainable bootstrapping or stalled growth. A revenue conversation is the essential next step before any investment conclusion.

---

## 2. Company Overview

| Field | Detail |
|---|---|
| Slug | shape |
| Website | https://shape.xyz |
| YC Partner | None listed |
| Status | Active |
| Industries | Analytics, Enterprise, AI |

Shape positions itself as "your AI data analyst" — a product that any business user can interact with in plain English to get data answers without requiring SQL skills, BI tool training, or data analyst availability.

---

## 3. Problem & Opportunity

The data accessibility gap is a chronic enterprise inefficiency:

- **Supply/demand mismatch:** Data analysts spend an estimated 30-50% of their time answering repetitive ad-hoc questions from non-technical colleagues. Every stakeholder who wants data has to wait for an analyst who wants to work on more complex problems.
- **BI tool failure:** Traditional self-service BI (Tableau, Looker, Power BI) requires sustained training investment and data team maintenance. Most self-service BI implementations effectively require analyst involvement anyway.
- **Query burden proliferation:** As teams become more data-driven, ad-hoc query volume grows faster than analyst headcount. The gap widens over time.

**Market context:**
- Global BI and analytics software market: ~$35B (2024), projected $60B+ by 2030
- Gartner estimates organizations waste 40%+ of data analyst time on ad-hoc reporting
- Natural language interfaces for data are a sustained area of enterprise investment

---

## 4. Product & Technology

**DataIQ Core engine (v3, launched October 2023):**
- Interprets natural language questions with analyst-level nuance
- Generates advanced SQL including multi-table joins, unions, and complex aggregations
- Explicitly states assumptions and caveats alongside answers (trust-building differentiator)
- Improves accuracy over time through usage patterns

**Product surface:**
- Dedicated web UI for plain English database queries
- Slackbot: answers data questions directly in Slack channels
- Microsoft Teams bot (Enterprise plan)
- Embeddable API plus React components: allows software companies to add AI-powered analytics to their own products
- Auto-generated charts without a separate BI tool
- Analyst review option: users can request human analyst verification for any answer

**Pricing:**
| Plan | Price | Users |
|---|---|---|
| Starter | $49/month | 2 (+$24.95 each additional) |
| Team | $499/month | 20 (+$24.95 each additional) |
| Enterprise | Custom | Unlimited |

30-day money-back guarantee on all plans. Built on GPT-4 custom agents with dataset pre-analysis; SOC 2 Type 1 certified.

---

## 5. Business Model

Shape operates a self-serve SaaS model with a bottom-up growth motion:
- Entry at $49/month minimizes friction for individual teams to start without procurement cycles
- Natural expansion: Team plan incentivizes growth when more than ~2 people adopt the tool
- Enterprise custom for organizations requiring unlimited users and white-glove support
- Embedded SDK is a potential B2B2C revenue stream if software companies adopt the API

The self-serve model and 30-day money-back guarantee reduce customer acquisition cost substantially compared to field-sales-heavy enterprise analytics competitors.

---

## 6. Market Size & Competitive Landscape

**TAM:** $35B+ (BI and analytics software). Adjacent AI data tools market expanding rapidly.

| Competitor | Funding | Threat Level |
|---|---|---|
| ThoughtSpot | $744M raised | High: well-funded incumbent with NL search |
| Tableau AI (Salesforce) | Acquired at $15.7B | High: distribution advantage |
| Looker AI (Google) | Acquired at $2.6B | High: GCP bundling |
| Mode Analytics | Acquired by ThoughtSpot | Medium |
| Seek AI / Julius | VC-backed | Medium: similar NL-to-SQL positioning |
| In-house GPT-4 builds | N/A | Structural risk: commoditization threat |

**Shape's defensibility thesis:**
- The DataIQ "analyst cognition" framing — stating assumptions, flagging caveats, improving with use — is the right approach for enterprise trust. Raw LLM-to-SQL outputs are unreliable; the additional accuracy and transparency layer is the commercial differentiator.
- Slackbot and Teams integration create workflow embeddedness that reduces churn
- Embedded SDK creates a second distribution channel that large incumbents do not pursue at this price point

---

## 7. Traction & Customers

Public signals suggest a product that is commercially live and actively used, but specific metrics are not disclosed.

**Positive indicators:**
- Live, transparent pricing with self-serve access
- SOC 2 Type 1 certification indicates real enterprise evaluations with compliance requirements
- Three product revision cycles from 2021 to October 2023 showing methodical iteration
- Analyst review option signals a feature born from actual customer feedback on accuracy concerns

**Unknowns:** Current MRR/ARR, customer count by plan tier, churn rate, and embedded SDK adoption.

The most critical gap: no external fundraise disclosed after 4 years of operation. This is either a signal of sustainable cash generation (a positive, rare outcome) or of inability to raise at attractive terms.

---

## 8. Team

**Namit Chadha - Founder & CEO**
- Product Design Lead at Meta: worked on Workplace and Messenger — products designed for non-technical users at massive scale, directly relevant to making data accessible
- Software Engineer at Goldman Sachs: quantitative background adds credibility for enterprise data tooling
- Repeat founder background referenced in bio

**Dominic Burt - Head of Design**
- Meta: Workplace, Facebook, Spark AR — strong pedigree for consumer-grade UX in enterprise contexts

**Victor Palanco - Chief of Staff**
- Co-founder and CFO at Hipnos (e-commerce startup): operational and financial experience

**Nikolay Kulmatitskiy - Head of Analytics**
- Meta: Facebook Ads, Workplace, Instagram — direct experience with analytics products and the needs of non-technical data consumers at scale

**Assessment:** The team is strong on product design and user experience — the most important competency for a non-technical data accessibility product. The gap is a dedicated AI/ML researcher; Shape's technical differentiation relies on LLM API access and prompt engineering rather than proprietary model development, which increases commoditization risk.

---

## 9. Financials & Funding

| Item | Status |
|---|---|
| Investors | Y Combinator (S21), Teamspace Inc |
| YC Partner | None listed |
| External rounds | None publicly disclosed |
| Time since YC | ~4 years (S21 Demo Day was August 2021) |
| Revenue | Not disclosed |

Four years post-YC with no disclosed external capital presents three interpretations: (1) the company is profitable on SaaS pricing and sustaining a lean London team, (2) a small round was raised quietly, or (3) growth has not reached thresholds attractive for a typical Seed/Series A. The answer to this question largely determines the investment recommendation.

---

## 10. Risks

1. **Crowded market:** Natural language-to-SQL is one of the most active categories in enterprise AI tooling. ThoughtSpot, Tableau AI, Power BI Copilot, and dozens of well-funded startups compete for the same buyer.
2. **Accuracy threshold:** NL-to-SQL accuracy in complex enterprise databases with unusual column naming and large table counts remains genuinely hard. One confidently wrong answer that drives a bad business decision destroys enterprise trust.
3. **Incumbents adding AI natively:** Tableau AI, Looker AI, and Power BI Copilot add natural language interfaces on existing BI installations with no switching cost for their customers.
4. **Small team vs. large competitors:** 4 people competing against companies with 100+ person sales and marketing teams is a distribution challenge that product excellence alone cannot solve.
5. **Funding gap:** Four years without an announced external round creates uncertainty about investor conviction and company momentum.
6. **LLM commoditization:** If future models make basic NL-to-SQL sufficiently reliable, the differentiation of the accuracy layer could erode.

---

## 11. Investment Recommendation

**Rating: Conditional Interest / Revenue Conversation Required**

Shape has built a coherent, well-designed product with a genuinely differentiated accuracy philosophy (analyst cognition, stated assumptions, caveats, analyst review fallback). The team is strong, particularly on product design. The pricing is aggressive and accessible.

The investment gating question is whether four years of operation has produced sustainable revenue or stalled growth. If Shape is at $300K+ ARR with acceptable churn, this is an interesting bet on a strong team in a large market. If revenue is minimal, the competitive environment has intensified significantly since S21 and the investment case weakens considerably. Schedule a 45-minute revenue and metrics conversation before any further investment process steps.

---

## 10 Founder Questions

1. **Current metrics:** What is your current MRR/ARR, month-over-month growth rate, and plan distribution (Starter / Team / Enterprise)? What is your average revenue per account?

2. **Churn:** What is your monthly churn rate, and what are the most common reasons users cancel? Is accuracy the primary churn driver?

3. **Funding:** Have you raised any external capital beyond YC? What has enabled you to operate for 4 years on a lean team, and what does a fundraise look like for you now?

4. **Accuracy benchmark:** How do you measure query accuracy across different database schemas and question complexity levels? How does DataIQ compare to direct GPT-4 prompting or ThoughtSpot in your own testing?

5. **Competitive differentiation:** Tableau AI, Power BI Copilot, and Looker AI are all adding natural language features. Why should an enterprise buyer switch to Shape rather than wait for their existing BI tool to improve?

6. **Embedded SDK traction:** How many external companies are using the embedded API/React components? What does that revenue look like, and which verticals are adopting it?

7. **Enterprise pipeline:** Do you have customers on custom Enterprise pricing? If so, what is the average contract value, and what triggered the upgrade from Team to Enterprise?

8. **Product roadmap:** What are your top 3 product priorities for the next 12 months? What has been built since the DataIQ launch in October 2023?

9. **Learning loop:** You claim Shape improves with every question. What does that mean technically — are you fine-tuning a model, maintaining a query pattern library, or something else?

10. **Team growth:** With 4 people, where are your biggest execution bottlenecks? What are your next 3 hires and what does the team look like at $1M ARR?
