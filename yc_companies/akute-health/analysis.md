# Akute Health — VC Analyst Investment Memo

**YC Batch:** S21 | **Location:** Austin, TX | **Category:** SaaS / B2B / Telemedicine / EHR
**Team:** 4 | **Founded:** 2018 | **Website:** https://www.akutehealth.com
**Data Confidence:** Medium — Website crawled with feature descriptions, pricing tier names, and pricing points ($300 and $550) visible; detailed feature list partially surfaced.

---

## Industry Reality and Underlying Pain

Electronic health record (EHR) software is one of the most widely criticized categories of enterprise software ever deployed. The EHR systems that dominate the American healthcare market — Epic, Cerner, athenahealth, eClinicalWorks — were designed in the 2000s for large hospital systems and large outpatient practices. They were built around workflows appropriate for multi-specialty group practices with dedicated administrative staff, billing departments, and IT support teams. They were not designed for the emerging categories of modern healthcare: direct primary care (DPC) practices where a single physician manages 300 to 600 patients on a membership model, digital health companies running asynchronous text-based care, or telemedicine platforms delivering care at scale without a traditional office visit structure.

The mismatch is severe. A DPC physician running a practice on a subscription model has fundamentally different workflow requirements than a fee-for-service family medicine practice. They need frictionless charting that does not slow down while billing codes are being generated (because they are not billing insurance). They need flexible patient communication tools because their business model depends on accessible, high-touch care. They need subscription management, not billing infrastructure. When a DPC physician is forced to use an EHR designed for insurance-based billing, they spend significant time fighting the software's assumptions — disabling features designed for a workflow that doesn't apply to them, working around screens that assume insurance information that they don't collect, and dealing with support teams that don't understand their care model.

The administrative burden on small practices is quantified and severe. Studies cite physicians spending one to two hours on documentation for every hour of patient care, with a significant portion of that time spent on EHR data entry that should be automated, streamlined, or eliminated. For a small practice or digital health company, this overhead is existential — it directly limits the number of patients a provider can see and the economics of the business.

## Why This Problem Deserves a Company Now

The proliferation of new care delivery models since 2018 — direct primary care, concierge medicine, digital health platforms, telehealth-only practices, employer health clinics — has created a customer segment that legacy EHR vendors have neither the product design capability nor the commercial interest to serve. Epic's smallest customer is a multi-physician practice; Akute's target customer is a single-physician DPC practice or a digital health startup with 5 to 50 providers.

The API economy in healthcare has matured significantly. The 21st Century Cures Act's data blocking provisions and the expansion of FHIR (Fast Healthcare Interoperability Resources) standards have created an infrastructure for more open EHR integrations, making it feasible to build a modern, programmable EHR that connects to the broader healthcare data ecosystem without building every component from scratch. The availability of Stripe for subscription billing, Twilio for messaging, and cloud infrastructure for compliant data storage means a small team can build a full-featured practice management and clinical documentation system without the engineering resources of a large company.

## What Customers Did Before

Before Akute, small practices and digital health companies used one of several unsatisfactory options. Simple Practice and TherapyNotes served mental health practices specifically. Jane App served physical therapy and allied health. Kareo and DrChrono served general small practices but with insurance billing as a primary workflow assumption. Many DPC physicians used homemade combinations of Google Workspace for documentation, Stripe for subscription billing, and a separate messaging app for patient communication — functional but requiring significant manual coordination and lacking the integrated clinical record that compliance requires. Some digital health companies built custom EHR systems internally, which is expensive (typically $500,000 to $2M in engineering cost) and hard to maintain.

## Product Mechanics

The Akute platform, based on the crawled website and features page, is a full practice management and clinical documentation system. The feature set includes charting (clinical documentation), scheduling, electronic prescriptions (eRx), patient messaging, and patient insights — described as "everything you need to run the show." The platform introduces "PatientPulse," described as "Intelligent Patient Cohorts and Automations at Scale," suggesting AI-driven patient population management capability that allows practices to identify patient groups (diabetics not seen in 12 months, subscribers approaching renewal, high-risk patients) and trigger automated outreach.

The pricing structure has three named tiers: Essentials at $300/month, Premium at $550/month, and a Developer tier (price not listed). The Developer tier is notable — it suggests an API-first integration layer designed for digital health companies building on top of Akute's infrastructure rather than using the UI directly. This is a B2B2B model component that could significantly expand the addressable market beyond direct EHR buyers to include health tech developers.

The "automation-first" framing is the key design philosophy: rather than requiring clinicians to manually complete every workflow step, Akute is designed to automate administrative workflows — appointment reminders, follow-up messages, prescription renewals, billing triggers — that currently consume clinical staff time.

## Key Wedge and Differentiation

The wedge is a purpose-built EHR for the emerging care delivery models that legacy systems cannot serve well. Direct primary care, digital health companies, and specialty telehealth practices all have workflow requirements that differ fundamentally from the insurance-based outpatient practice that Epic and athenahealth were designed for. Akute's programmable and customizable architecture — described explicitly in the YC profile as "fully programmable and customizable" — allows practices to configure the EHR around their actual workflow rather than adapting their workflow to the EHR's assumptions.

The exceptional customer support claim — "same-day customer support, 7-minute response time, 24-hour average resolution time" — is a meaningful differentiator in a space where EHR support is notoriously slow and expensive. For a small practice or early-stage digital health company, the ability to get a support issue resolved in hours rather than days or weeks is operationally significant. The team's own description positions agility and customer support as core to their differentiation: "In a space of legacy tech, our team and platform's agility and exceptional customer support makes us stand out."

## Customer Profile

Akute's stated target customers are direct primary care companies and digital health companies. DPC practices are typically one to three physician practices running on monthly subscription models with 300 to 600 patient panels. Digital health companies range from telemedicine startups to employer health platforms to specialty care delivery companies (mental health, weight loss, sexual health) that run either synchronous or asynchronous care models. The buyer in both cases is the practice owner/founder or the VP of Clinical Operations. The daily users are the clinical providers (physicians, nurse practitioners, physician assistants) and administrative staff.

The Essentials tier at $300/month and Premium at $550/month are accessible price points for small practices and early-stage digital health startups. The Developer tier likely serves digital health companies that need EHR infrastructure for a larger patient population managed through a custom application rather than the Akute UI directly.

## Business Model and Pricing

The business model is a SaaS subscription with three tiers: Essentials ($300/month), Premium ($550/month), and Developer (price not specified). The monthly pricing model is well-suited to both small DPC practices (predictable cost structure) and digital health startups (no upfront capital commitment). The Developer tier is potentially higher-value per customer if priced on API call volume or patient seat count. If a digital health company with 10,000 patients is using Akute as infrastructure at a per-patient or per-provider rate, the revenue per customer could be substantially higher than the Essentials/Premium list price. Expansion revenue within customers as they grow their patient panels represents a natural upsell mechanism.

## Competitive Landscape

The modern EHR market for small and innovative practices has attracted several competitors. Elation Health targets DPC practices specifically with a direct primary care-focused EHR and has a meaningful market share in that segment. Canvas Medical is an API-first EHR targeted at digital health companies with a programmable clinical infrastructure. Healthie focuses on nutrition and wellness practices with a similar SaaS model. Hint Health provides practice management software specifically for DPC practices, often used alongside a separate EHR. Simple Practice serves mental health practitioners. The specific Akute positioning as "automation-first" with strong customer support, serving both DPC and digital health companies in a single platform, differentiates it from segment-specific competitors like Elation (DPC-only) or Canvas (API-first without a full clinical UI).

The legacy EHR vendors (athenahealth, eClinicalWorks, Kareo) are not typically competing for Akute's core customers, as those vendors are oriented toward insurance-based billing workflows that don't fit the DPC or digital health care model.

## Expansion Path

The Developer tier API product is the most natural expansion path — digital health companies building on Akute's infrastructure as a healthcare-compliant data layer would significantly increase revenue per customer and create a platform business rather than a pure EHR business. As digital health companies scale, Akute's revenue scales with them (more patients, more API calls, more providers). Adding revenue cycle management and insurance billing support would open the market to fee-for-service practices, though this risks scope creep from the core DPC/digital health positioning. The PatientPulse population management feature could be expanded into a care management platform for practices managing chronic disease populations — a growing need as value-based care adoption increases. The Australian customer (Cowan Group, referenced in albiware news but relevant only as a data point about international health tech adoption) suggests international markets are accessible.

## What Is Missing from Public Data

The team of 4 people is noted in the YC profile, but no founder names are listed — this is an unusual gap for a YC company and makes it impossible to assess founder backgrounds or domain expertise. The customer count is not disclosed. Whether the company is growing, stable, or declining revenue is not evidenced publicly. The PatientPulse feature is described but with no specifics on what AI capabilities it uses or what outcomes customers have achieved with it. The Developer tier pricing is not disclosed, which is the most strategically important pricing to understand for assessing the platform expansion thesis. Whether Akute has any notable digital health customers (larger names that validate the platform's ability to handle scale) is not evidenced.

## Founder Interview Questions

1. The YC profile lists 4 team members but no founder names. Who are the founders, what are their backgrounds in healthcare and software, and what personal experience drove them to build an EHR?

2. How many customers are currently on each pricing tier, and what is the breakdown between DPC practices, digital health companies, and other care delivery models?

3. The Developer tier is listed but not priced. What is the pricing model for API access, and which customers are currently using Akute as infrastructure rather than as a UI-based EHR?

4. PatientPulse is described as "Intelligent Patient Cohorts and Automations at Scale" — what AI capabilities underlie this feature, and can you share a specific customer outcome where it measurably improved care or practice operations?

5. Canvas Medical is an API-first competitor targeting digital health companies with a programmable EHR. How do you differentiate against Canvas when talking to a digital health startup choosing their EHR infrastructure?

6. The "exceptional customer support" claim with a 7-minute response time and 24-hour resolution time is a significant operational commitment for a 4-person team. How do you maintain this SLA as the customer base grows?

7. What is current MRR and how has it trended over the past 12 months?

8. DPC practice growth has slowed from peak enthusiasm around 2019-2021. Is the DPC market still growing as a customer segment for Akute, or has the growth shifted more toward digital health companies?

9. How does the "automation-first" design manifest in the actual product — which specific administrative workflows does Akute automate out of the box, and which still require manual steps?

10. The healthcare data compliance requirements (HIPAA Business Associate Agreements, data residency, audit logging) are significant for any EHR vendor. What is your infrastructure architecture for compliance, and have you passed any third-party security audits?
