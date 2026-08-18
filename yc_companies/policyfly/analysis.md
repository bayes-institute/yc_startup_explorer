# Investment Memo: PolicyFly

**Batch:** W22 | **Founded:** 2018 | **Team:** 30 | **Location:** New York City, NY
**Tagline:** Modernizing Specialty Insurance

---

## 1. Industry Reality and Underlying Pain

Specialty insurance -- Excess and Surplus (E&S) lines covering hard-to-place risks like cyber, flood, trucking, directors and officers, and professional liability -- is a $200B annual market in the United States alone. Despite this scale, the operational infrastructure of specialty insurance remains largely stuck in a pre-digital era. The fundamental unit of work in specialty insurance is a submission: a risk is presented by an agent or broker to an underwriter, who evaluates it, prices it, negotiates terms, binds coverage, and manages the policy through renewal.

Every step of this process, from submission intake to policy issuance, currently runs on email. Agents send submissions as attachments. Underwriters print them, review them, and reply by email with quotes. Binders are sent as Word document attachments. Policy documents are emailed PDFs. Endorsements, renewals, and cancellations are tracked in shared inboxes and personal spreadsheets. Loss runs and claims data are exchanged in formatted Excel files.

The consequences of this architecture are severe: submissions get lost, prioritization is ad hoc, underwriting decisions lack data consistency, back-office policy administration is a manual labor center, and carriers and MGAs cannot get real-time visibility into their book of business performance. The specialty segment is particularly complex because every program has unique underwriting criteria, rating factors, forms, and approval workflows -- unlike standard personal lines, which can be forced into commodity software molds.

---

## 2. Why This Problem Deserves a Company Now

The specialty insurance market is growing rapidly, driven by hardening standard lines (carriers abandoning coverage in catastrophe-prone geographies and complex risk classes), expansion of E&S eligibles, and new risk categories like cyber and cannabis that require bespoke underwriting. This growth is running headfirst into operational bottlenecks that manual email workflows cannot absorb.

Simultaneously, the Insurtech wave of 2016-2021 largely bypassed specialty. Venture investment flooded into consumer-facing carriers and personal lines automation. The enterprise software for the wholesale and specialty segment -- MGAs, program administrators, syndicates, and E&S carriers -- received very little. This creates a greenfield opportunity for the first credible platform purpose-built for this segment.

PolicyFly was founded in 2018 -- before the Insurtech hype cycle -- by operators who built custom insurance platforms repeatedly and recognized the pattern. The maturity of their team (30 people, W22 batch but founded in 2018) and their $1B+ in premium processed suggests they are past the question of product-market fit and into the question of scale and market penetration.

---

## 3. What Customers Did Before

Specialty insurers have managed submissions through:

- **Email and shared inboxes**: The primary workflow tool. Submissions arrive as email attachments, are triaged manually, and responses are composed by hand. High-volume programs may receive hundreds of submissions weekly with no systematic prioritization.
- **Spreadsheets for tracking**: Internal pipeline management lives in Excel. Each underwriter may have their own tracking sheet, making management visibility impossible.
- **Custom-built internal tools**: Larger MGAs and carriers have paid for bespoke platforms -- often built by firms like Croscon (PolicyFly's founding studio) -- that are expensive to maintain, slow to update, and not interoperable.
- **Legacy policy admin systems** (Applied Epic, Vertafore, rater platforms): Designed for standard personal or commercial lines, these systems require extensive workarounds for specialty programs and do not handle the submission-to-bind workflow natively.
- **Manuscript forms in Word**: Policy documents are authored and revised in Microsoft Word, with versions tracked manually. This is standard practice even at large institutions.

The result is that underwriters spend a substantial fraction of their time on administrative work -- data entry, email management, document formatting -- rather than on the underwriting judgment they were hired to apply.

---

## 4. Product Mechanics

PolicyFly is a full-stack growth and operations platform for specialty insurers, operating across six functional modules:

**Capture:** Automates submission intake and prioritization. Every submission entering the system is automatically parsed, categorized by risk type and program, and routed to the appropriate underwriting queue. This replaces the shared inbox triage model and ensures no submission falls through the cracks.

**Underwrite:** Provides a structured underwriting workbench where risk data is organized, key metrics are surfaced, and decisions can be made with contextual information rather than scattered across email threads.

**Manage:** Full policy lifecycle administration -- binding, endorsements, cancellations, renewals -- handled within the platform rather than via email and Word documents.

**Automate:** Workflow automation that eliminates bottlenecks across the submission-to-bind process. Custom workflows can encode each program's unique approval logic, rating rules, and form requirements.

**Integrate:** Data connections to existing industry systems and third-party data sources to support data-driven underwriting.

**Measure:** Real-time reporting and performance tracking across the book. This gives leadership visibility that is entirely absent in an email-based operation -- loss ratios by program, submission flow, bind rates, renewal tracking.

The platform serves four distinct customer types: Coverholders, MGAs/MGUs/Program Administrators, Syndicates, and Carriers/Insurers. Each has slightly different workflow requirements, suggesting PolicyFly has built configurable program structures rather than a single fixed workflow.

---

## 5. Key Wedge and Differentiation

PolicyFly's founding story is the wedge: the team repeatedly built custom platforms for specialty insurers and observed the same requirements pattern across multiple clients. That repeated exposure gives them both a data advantage (knowing what every program type needs) and a credibility advantage.

Key differentiators:

1. **Specialty-only focus**: Every design decision is made for E&S and specialty lines. There is no compromise with standard lines or personal lines use cases.

2. **Program configurability**: Each specialty program has unique forms, rating factors, and workflow logic. PolicyFly's approach of configuring each program rather than forcing programs into a standard mold is architecturally important.

3. **Full-lifecycle coverage**: Many competitors address one slice. PolicyFly's six-module stack creates an end-to-end platform play that creates switching costs once multiple modules are in use.

4. **Operator-founder advantage**: Three co-founders with direct experience building these systems commercially (Croscon) before founding PolicyFly brings market credibility that pure-tech founders would lack in this conservative industry.

5. **$1B+ in premium processed**: This is a meaningful proof point of production-grade reliability and scale.

---

## 6. Customer Profile

**Primary buyer:** Chief Underwriting Officer, Head of Operations, or COO at an MGA, program administrator, or specialty carrier.

**Company profile:** MGAs and program administrators managing $20M-$500M+ in premium, operating 1-10 specialty programs. Syndicates at Lloyd's of London represent a sophisticated, high-value segment.

**Buying trigger:** Pain of lost submissions, underwriter burnout from administrative load, an audit or compliance requirement exposing data management gaps, or a new program launch requiring rapid deployment of infrastructure.

---

## 7. Business Model and Pricing

Public pricing is not disclosed. Based on the segment and product scope, the likely model is:

**SaaS subscription** priced per program, per user, or as a percentage of premium managed on the platform. The per-program model aligns well with how MGAs think about their business and creates natural upsell opportunities as customers launch additional programs.

Given PolicyFly's role in processing $1B+ in premium, a basis-point pricing model (e.g., 5-15 bps on premium managed) would be another plausible structure that scales with customer success and creates a large ACV at volume.

At 30 employees with no current job postings listed, the business appears to be in a consolidation phase focused on deepening existing customer relationships rather than aggressive headcount expansion.

---

## 8. Competitive Landscape

**Vertafore and Applied Epic**: Legacy distribution management systems used broadly across the insurance industry. Not purpose-built for specialty workflows; require expensive customization.

**Xuber / Insuresoft**: Policy admin systems targeting specialty and London market. More established but historically on-premise, expensive to implement, and slower to evolve.

**Insurtech point solutions**: Companies like Federato (underwriting triage AI), Relay Platform (submission clearing), or Cytora (risk intake) address sub-components of the workflow. These could be complementary or competitive.

**Custom builds**: The biggest competitive reality is that many larger MGAs have invested in custom platforms and are reluctant to migrate. PolicyFly's pitch must demonstrate that ongoing maintenance cost of custom tools exceeds the migration cost to a purpose-built platform.

The competitive position is strongest against legacy systems and custom builds. The emerging risk is from well-funded Insurtech players who pivot to serve the specialty segment after proving themselves in adjacent markets.

---

## 9. Expansion Path

**Program depth**: Moving from powering one program per customer to becoming the operating system for all programs at that institution. Each new program is incremental revenue with minimal additional sales cost.

**Geographic expansion**: The London market (Lloyd's syndicates) and the European specialty market represent meaningful expansion targets where similar email-based workflows exist.

**AI-native underwriting assistance**: The next logical evolution is adding AI directly to the underwriting decision workflow -- using historical loss data, third-party risk signals, and portfolio analytics to recommend pricing and terms.

**Data products**: The aggregated, anonymized data on specialty program performance -- submission volumes, bind rates, loss ratios by risk class -- is potentially valuable to carriers, reinsurers, and market participants as a benchmarking product.

**Marketplace play**: At sufficient scale, PolicyFly could become a submission marketplace connecting agents/brokers directly to underwriters on the platform, capturing a percentage of the premium flow or a placement fee.

---

## 10. What Is Missing from Public Data

- **ARR and growth rate**: No disclosed revenue figures. At 30 employees and $1B+ premium processed, there should be meaningful ARR -- but whether this is $3M or $15M changes the investment story substantially.
- **Net Revenue Retention**: In a multi-program, configurable platform, NRR is the key metric. Are customers expanding from 1 to 3 programs?
- **Customer concentration**: How much of the $1B+ is concentrated in a few large customers? Specialty insurance can be lumpy.
- **Implementation timelines and costs**: Custom program configuration takes time and resources. What is the average time-to-live for a new program, and what is the professional services component of their revenue?
- **AI investment**: The Automate and Underwrite modules imply some AI capability, but the depth of AI integration versus traditional workflow automation is not clear from public materials.
- **The "73+" metric**: The product page mentions "73+" -- likely programs, customers, or markets -- but the context is unclear.
- **Competitive win/loss dynamics**: Given the founders' origin in custom-build services, it is important to understand whether they are successfully winning against entrenched custom platforms.

---

## 11. Founder Interview Questions

1. You were building custom insurance platforms at Croscon before starting PolicyFly -- how many times did you build essentially the same product for different clients, and what was the moment you decided to productize it rather than keep building bespoke?

2. The specialty insurance market is notably conservative and relationship-driven. What does your typical sales process look like -- who do you sell to, how long does it take from first conversation to signed contract, and what has been the most common objection?

3. The product page references "+90%," "$1B+," and "73+" as headline metrics -- can you tell us what each of those refers to and how they have trended over the past 12 months?

4. You serve four customer types: Coverholders, MGAs, Syndicates, and Carriers. Which segment generates the most revenue today, which is growing fastest, and where do you see the greatest long-term value?

5. Program configuration appears to be a significant part of your go-to-market -- how long does it take to onboard a new program, and what is the ratio of professional services to SaaS revenue in your model?

6. How are you thinking about AI within the underwriting workbench -- is the current product primarily workflow automation, or have you built AI-driven recommendation or risk-scoring capabilities, and what is the roadmap?

7. Your solution page emphasizes what you do not do (no off-the-shelf, no standard lines, no black-box automation). What is the biggest temptation you have had to compromise on this focus, and how have you resisted it?

8. What does the competitive landscape look like from where you sit -- who do you most frequently encounter in deals, and what is your win rate against each?

9. At 30 people with zero current job postings, it appears you are in a deliberate growth management phase. What is the strategic rationale -- are you focused on profitability, on deepening existing customer relationships, or something else?

10. The London market and Lloyd's syndicates represent a natural expansion for specialty insurance software. Have you entered that market, and if not, what is your timeline and go-to-market approach?
