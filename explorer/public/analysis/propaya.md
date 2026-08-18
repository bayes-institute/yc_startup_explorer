# Propaya -- VC Investment Memo

**Batch:** S24 | **Stage:** Early (Seed) | **Team Size:** 2 | **Location:** San Francisco
**Tagline:** AI commercial lease abstractions and review

---

## 1. Industry Reality and Underlying Pain

Commercial real estate lease review is among the most labor-intensive document processing tasks
in any professional services domain. A single commercial lease -- for a retail storefront,
office suite, industrial warehouse, or medical office -- is typically 30-200 pages of dense
legal language. The lease contains dozens of economically significant clauses: base rent, rent
escalation schedules, CAM (common area maintenance) charges and reconciliation caps, tenant
improvement allowances, options to renew or expand, co-tenancy provisions, permitted use
restrictions, subletting rights, termination provisions, holdover penalties, and SNDA
requirements.

For brokers, corporate real estate teams, and attorneys, every lease transaction requires a full
abstraction: extracting each material clause into a structured format, cross-referencing rent
schedules, and producing a summary that non-lawyers can act on. For a portfolio of properties,
this process must be repeated for every lease, then maintained as leases are modified, extended,
or replaced.

The cost is significant and poorly served by existing tools. A law firm charges $500-$2,500 per
lease abstract depending on complexity. In-house real estate teams hire specialized paralegals
or lease administrators at $60,000-$90,000/year. Lease administration platforms (CoStar,
ProLease, Yardi) require manual data entry to populate. The result: lease review is consistently
one of the largest line items in corporate real estate operations, scaling linearly with
portfolio size.

---

## 2. Why This Problem Deserves a Company Now

Three factors converge in 2024-2026:

**LLM document understanding is now accurate enough for legal extraction.** Lease clauses are
linguistically complex but structurally predictable -- escalation language, renewal option
language, and CAM reconciliation clauses follow patterns that, once learned by an LLM trained
on sufficient lease corpora, can be reliably extracted with high confidence. The citation
requirement (linking every extracted value to the specific clause) allows professionals to
verify AI output without reading the entire document.

**FASB ASC 842 / IFRS 16 has created sustained demand.** The 2019 accounting standard changes
requiring operating leases to be carried on balance sheets created a one-time surge in lease
abstraction demand -- every public company had to abstract every lease. The sustained compliance
requirement (ongoing abstraction for new leases, renewals, modifications) maintains elevated
demand.

**Commercial real estate transaction volume is rebounding.** After the 2022-2023 rate-driven
slowdown, transaction volume in commercial real estate is returning, creating new lease activity
that requires review. Simultaneously, office lease restructuring and subletting activity driven
by hybrid work is generating amendment and modification review demand.

---

## 3. What Customers Did Before

Before AI-native lease abstraction tools, commercial real estate professionals handled lease
review through:

- **Outside counsel:** Attorneys performed full lease review at $400-$800/hour. Standard review
  for a 50-page office lease with full abstract: $1,500-$5,000. For portfolio transactions
  involving 50-100 leases, this cost became a meaningful budget line.
- **Paralegal or lease administrator:** In-house teams employed specialized lease administrators
  who read leases manually and populated data into spreadsheets or lease administration platforms.
  Process per lease: 2-6 hours depending on complexity.
- **Offshore legal process outsourcing (LPO):** Companies like Integreon or Consilio offered
  offshore paralegal teams for lease abstraction at lower hourly rates but with quality
  variability and slower turnaround.
- **Manual data entry into lease platforms:** Tools like Yardi, MRI, CoStar, and ProLease
  require human-entered data -- the software manages the data, but the abstraction itself is
  manual.
- **Spreadsheet-based portfolio tracking:** Small to mid-size portfolios were often tracked in
  Excel, with lease key dates, rents, and options entered manually and maintained via recurring
  calendar reminders.

The net result: lease review was expensive, slow (typical turnaround of 3-10 business days),
inconsistent across reviewers, and created data that was static rather than linked to the
underlying document.

---

## 4. Product Mechanics

Propaya's core product delivers automated lease abstraction and analysis:

**Upload and intake:** Users drag and drop lease documents (PDF). The system accepts leases in
their native format without preprocessing.

**Automated abstraction:** The AI extracts key lease terms -- base rent, escalation schedule,
lease term, renewal options, TI allowance, CAM provisions, subletting rights, permitted use,
termination provisions, and custom fields -- into a structured format.

**Citation linking:** Every extracted data point is linked to the specific clause in the
document where the information appears. This enables one-click verification of any abstracted
term against the source text.

**Export:** Abstractions can be exported to Word and Excel for use in external workflows, or
fed into a built-in net effective rent (NER) calculator.

**Customization:** Users can choose from a curated set of standard lease data fields or define
custom extraction fields appropriate to their transaction type or portfolio.

**Portfolio management:** A built-in lease management system for tracking portfolio-level
information -- including critical date alerts (lease expirations, renewal option notice
deadlines, CAM reconciliation periods).

**Collaboration:** Team-level access controls and multi-user workflow support.

**Market benchmarks and deal evaluation tools:** The company description mentions benchmarking
and deal evaluation tools for negotiation -- a second product layer beyond pure abstraction,
potentially providing market rent comparisons or lease term benchmarks.

The headline claims are meaningful: 10,000+ leases abstracted and 100,000+ hours saved -- at a
team size of 2, this implies significant automation leverage and early traction.

---

## 5. Key Wedge and Differentiation

**Citation-grounded extraction.** The core failure mode of AI document review is unverifiable
output -- a summary that sounds correct but contains subtle errors is worse than no summary
because it creates false confidence. By linking every extracted field to the specific clause
that generated it, Propaya gives professionals the ability to spot-check AI output at the field
level in seconds rather than re-reading the entire lease.

**Export-ready data structure.** Propaya emphasizes Word and Excel export -- output that fits
directly into existing workflows (broker abstractions in Word, portfolio tracking in Excel)
rather than requiring adoption of a new system of record.

**Founder credibility:** Reader Wang (SpaceX Starship engineer, Stanford MS, active property
manager with 70+ rental units) has direct skin in the game -- he experiences the lease
management pain personally, not just theoretically. Jake Golas (Epic Systems software developer)
brings enterprise software experience from a company known for complex document and workflow
management.

The pivot from broader property management software (first YC launch) to the narrower commercial
lease abstraction focus (second YC launch) suggests disciplined product prioritization based on
where they found traction -- typically a healthy signal.

---

## 6. Customer Profile

**Primary buyers:**
- Commercial real estate brokers (tenant rep and landlord rep) at small-to-mid-size brokerages
- Heads of real estate and corporate real estate directors at companies managing multi-location
  portfolios
- Real estate attorneys at small law firms and in-house legal departments handling lease
  transactions
- Asset managers and property managers at commercial real estate owners and operators

**Use case distribution:**
- Transaction lease review: brokers reviewing a lease before advising a client on terms
- Portfolio abstraction: corporate tenants who need all their leases abstracted for FASB ASC
  842 compliance or portfolio strategy
- Lease modification and amendment review: legal teams processing addenda and amendments

**Market size signal:** 10,000+ leases abstracted at a team size of 2 implies significant
automation leverage. At average review times of 3-6 hours per lease, the 100,000+ hours saved
claim implies a large installed user base relative to team headcount.

---

## 7. Business Model and Pricing

Pricing is not publicly disclosed. The expected model:

**Per-lease pricing:** A per-document fee for each lease abstracted, analogous to the attorney
model they are disrupting. Likely $20-$100 per lease depending on complexity and tier.

**Subscription with volume credits:** Monthly subscription for a defined number of lease
abstractions, with overage pricing -- suitable for high-volume users like large brokerages or
portfolio-heavy corporate tenants.

**Enterprise/portfolio pricing:** Flat-rate access for unlimited abstractions within a defined
portfolio or time period, appealing to corporate real estate teams and large law firms.

The economics from the customer side are compelling: if Propaya charges $50-$100 per lease and
the alternative is $500-$2,500 in attorney time, the ROI is immediate and obvious. Even at
$200/lease, a 10x discount to outside counsel is a clear buy.

The market benchmarks and deal evaluation tools may command premium pricing -- if Propaya can
tell a tenant that a proposed rent escalation of 3% per year is above market for their submarket
and property type, that intelligence is worth significant fees to a negotiating party.

---

## 8. Competitive Landscape

| Competitor | Positioning | Gap vs. Propaya |
|---|---|---|
| Kira Systems (acquired by Litera) | AI contract review for law firms | Broad contract review; less CRE-specific; expensive enterprise focus |
| Luminance | AI legal review platform | Broad legal AI; not specialized for lease terms and negotiation |
| CoStar / ProLease | Lease administration SaaS | Requires manual data entry; no AI extraction |
| Yardi | Property management platform | Broad PM suite; abstraction is manual/human-driven |
| Prophia | AI lease management for commercial RE | Direct competitor; similar extraction focus |
| Generic PDF AI tools | General document Q&A | No lease-specific data model, no citation, no NER calculator |

The most relevant direct competitor is Prophia, which is also an AI-native lease abstraction
tool for commercial real estate. Understanding how Propaya differentiates from Prophia is
essential -- both are building the same product for the same buyer.

---

## 9. Expansion Path

**Near term:**
- **Market benchmarking layer:** The deal evaluation and negotiation benchmarking feature is
  the highest-value adjacent capability. Access to market rents, typical CAM caps, and standard
  renewal terms by submarket transforms Propaya from a time-saving tool into a deal intelligence
  platform.
- **Lease comparison across portfolio:** For corporate tenants, comparing terms across all leases
  in the portfolio -- finding inconsistencies, identifying unfavorable terms, flagging upcoming
  renewal deadlines -- is a high-value use case.
- **Amendment and modification tracking:** As leases are modified, tracking changes against the
  base abstract and updating the data creates ongoing subscription value.

**Medium term:**
- **Integration with lease administration platforms:** Pushing abstracted data directly into
  Yardi, MRI, and CoStar eliminates the manual re-entry step that currently bridges Propaya's
  output to systems of record.
- **Landlord-side tools:** Landlords and asset managers need to review tenant lease abstracts
  when acquiring properties with existing tenants -- a transaction-driven use case with high
  urgency and willingness to pay.
- **Lease negotiation assistance:** AI-generated redlines and suggested counter-proposals based
  on market data moves Propaya from review tool to advisory tool.

**Long term:**
- With a large corpus of abstracted lease data, Propaya holds a proprietary dataset of
  commercial lease terms across markets, property types, and time periods. This data asset has
  significant value to market research firms, investors, and policy makers -- and could support
  a data licensing or market intelligence revenue stream.

---

## 10. What Is Missing from Public Data

- **Revenue and customer count:** No ARR or paying customer count publicly disclosed. 10,000+
  leases abstracted is a usage metric, not a revenue metric -- understanding conversion from
  free trials to paid, and average contract value, is critical.
- **Pricing structure:** No pricing disclosed publicly. Understanding whether they charge
  per-lease, per-seat, or per-portfolio determines the revenue model and expansion economics.
- **Accuracy rate:** What is the field-level extraction accuracy for commercial leases, and what
  is the false negative rate (missed clauses)? For legal professionals, a missed renewal option
  notice deadline could cost a client millions.
- **Comparison to Prophia:** Prophia appears to be a direct competitor. What do customers who
  chose Propaya over Prophia cite as the reason?
- **Commercial vs. residential scope:** Reader Wang manages 70+ residential rental properties
  -- is the product focused on commercial leases only, or does it also serve residential lease
  review? These are meaningfully different legal documents.
- **Benchmarking data source:** The market benchmarks and deal evaluation tools -- where does
  the benchmark data come from? Proprietary lease corpus, licensed market data, or crowdsourced
  from users?

---

## 11. Founder Interview Questions

1. What is your field-level extraction accuracy on critical lease terms -- specifically renewal
   option notice deadlines, rent escalation schedules, and CAM reconciliation caps -- and what
   quality assurance process catches cases where the AI extracts incorrectly?

2. The company description mentions market benchmarks and deal evaluation tools for negotiation
   -- is that live functionality in the product today, and if so, what is the data source for
   the benchmarks?

3. You mention 10,000+ leases abstracted -- what percentage of those went through a paid plan
   versus a free trial, and what is your current ARR?

4. Prophia appears to be building a very similar product -- what do customers who choose Propaya
   over Prophia cite as the primary reason, and where does Prophia win?

5. Reader, you actively manage 70+ rental properties -- has the product been used on your own
   portfolio, and has that personal use uncovered edge cases or requirements that would not
   have surfaced from external customer feedback alone?

6. How do you handle the liability question -- when a professional relies on a Propaya-generated
   abstraction and misses a critical lease term, what is Propaya's legal posture, and how does
   that affect your sales conversations with attorneys and brokers?

7. What is the typical onboarding experience -- how long does it take from first upload to a
   professional trusting Propaya's output enough to use it as their primary review tool, and
   what is the dropout rate during that trust-building period?

8. You have pivoted from property management software to commercial lease abstraction -- what
   specific signal drove that pivot, and did you bring any customers from the earlier product
   to the current one?

9. What integration partnerships are you pursuing with lease administration platforms (Yardi,
   MRI, CoStar, ProLease), and are any of those conversations advanced enough to affect
   near-term distribution?

10. At a team of 2, what is the most important hire you would make with your next capital raise,
    and what does the path to product and team scale look like over the next 18 months?
